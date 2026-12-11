"""Offline fixture input and packet boundaries. No model execution is claimed."""
import copy
import csv
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import prepare_test_run as pt

class Milestone4(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        for name in ('test-data','config','schemas'):shutil.copytree(ROOT/name,self.root/name)
        shutil.copy(ROOT/'.gitignore',self.root/'.gitignore')
        subprocess.run(['git','init','-q',str(self.root)],check=True)
        self.old=pt.rt.ROOT;self.oldi=pt.intake.ROOT
        pt.rt.ROOT=pt.intake.ROOT=self.root
    def tearDown(self):
        pt.rt.ROOT=self.old;pt.intake.ROOT=self.oldi;self.temp.cleanup()
    def test_native_formats_and_one_change_each(self):
        reference=next(csv.reader((ROOT/'sources/tracker-mock-2026-11-21.csv').read_text().splitlines()))
        normal=self.root/'test-data/normal'
        baseline={p.relative_to(normal):p.read_bytes() for p in normal.rglob('*') if p.is_file()}
        for case in pt.CASES:
            folder=self.root/'test-data'/case
            self.assertEqual(next(csv.reader((folder/'tracker.csv').read_text().splitlines())),reference)
            data=json.loads((folder/'intake.json').read_text());pt.intake.validate(data)
            self.assertEqual(data['context'],json.loads((folder/'context.json').read_text()))
            self.assertEqual(data['public_brief']['text'],(folder/'public-brief.md').read_text())
            actual={p.relative_to(folder):p.read_bytes() for p in folder.rglob('*') if p.is_file()}
            self.assertEqual(set(actual),set(baseline))
            if case!='normal':self.assertEqual(sum(actual[p]!=baseline[p] for p in baseline),1)
    def test_fixture_intake_and_public_separation(self):
        pt.prepare('normal','test')
        run=self.root/'work/runs/test';m=pt.rt.read(run/'manifest.json')
        self.assertTrue(m['fixture']);self.assertFalse(m['capabilities']['web'])
        pt.rt.prepare(run,'prospect-finder')
        packet=(self.root/'work/active/prospect-finder/packet.json').read_text()
        self.assertIn('lantern-offer.html',packet)
        for private in ('MOCK_RELATIONSHIP_ONLY','MOCK-101','mock-relationship','human-replies','expected'):
            # Contract mentions no expected answers; only inspect supplied inputs.
            self.assertNotIn(private,json.dumps(json.loads(packet)['inputs']))
        self.assertTrue((self.root/'work/pilot-inputs/test/intake-receipt.json').exists())
    def test_all_tricky_cases_initialize_as_fixture(self):
        for case in pt.CASES[1:]:
            pt.prepare(case,case)
            self.assertTrue(pt.rt.read(self.root/'work/runs'/case/'manifest.json')['fixture'])
    def test_interactive_demo_keeps_fictional_data_and_separate_review_mode(self):
        result=pt.prepare('normal','demo',interactive=True)
        state=pt.rt.read(self.root/'work/runs/demo/manifest.json')
        self.assertTrue(state['fixture'])
        self.assertEqual(result['review_mode'],'interactive')
        self.assertEqual(pt.rt.status(self.root/'work/runs/demo')['review_mode'],'interactive')
        self.assertEqual((self.root/'work/runs/demo/human-decisions.jsonl').read_text(),'')
        pt.rt.render(self.root/'work/runs/demo')
        self.assertIn('Scripted replies are disabled',(self.root/'work/runs/demo/views/source-review.md').read_text())
    def test_reject_live_url_duplicate_and_path_escape(self):
        case=self.root/'test-data/normal';path=case/'public-sources.json';base=pt.rt.read(path)
        for change in ('url','duplicate','escape'):
            v=copy.deepcopy(base)
            if change=='url':v['pages'][0]['url']='https://real.invalid/funder'
            elif change=='duplicate':v['pages'].append(copy.deepcopy(v['pages'][0]))
            else:v['pages'][0]['file']='../context.json'
            path.write_text(json.dumps(v))
            with self.assertRaises((pt.rt.Blocked,ValueError)):pt.public_sources(case)
    def test_reject_real_mode_and_no_overwrite(self):
        pt.prepare('normal','test');run=self.root/'work/runs/test'
        before=(run/'manifest.json').read_bytes()
        with self.assertRaises(pt.rt.Blocked):pt.prepare('normal','test')
        self.assertEqual(before,(run/'manifest.json').read_bytes())
        m=pt.rt.read(run/'manifest.json');m['fixture']=False;m['capabilities']['fresh_agents']=True;pt.rt.store(run,'manifest.json',m)
        with self.assertRaisesRegex(pt.rt.Blocked,'fixture run'):pt.rt.prepare(run,'prospect-finder')
    def test_stale_fixture_packet_rejected(self):
        pt.prepare('normal','test');run=self.root/'work/runs/test';pt.rt.prepare(run,'prospect-finder')
        slot=self.root/'work/active/prospect-finder';packet=pt.rt.read(slot/'packet.json')
        output={'result':{'queries':[],'source_clusters':[],'candidates':[],'unverified_leads':[],'gaps':[],'limits':['Synthetic validation only']},'usage':{'queries':0,'open_attempts':0},'limits':[]}
        (slot/'output.json').write_text(json.dumps(output))
        receipt={'agent_id':'fixture-validation','fresh':True,'mode':'fixture','dispatch_ref':'unit test','completed_at':'2026-12-08','packet_fingerprint':pt.rt.digest(packet)}
        rp=self.root/'receipt.json';rp.write_text(json.dumps(receipt))
        m=pt.rt.read(run/'manifest.json');m['fixture_public_sources']['pages'][0]['body']='changed';pt.rt.store(run,'manifest.json',m)
        with self.assertRaisesRegex(pt.rt.Blocked,'fixture sources are stale'):pt.rt.ingest(run,'prospect-finder',rp)
    def test_unsafe_run_name_and_inconsistent_inputs(self):
        with self.assertRaises(pt.rt.Blocked):pt.prepare('normal','../../escape')
        p=self.root/'test-data/normal/context.json';p.write_text('{}')
        with self.assertRaisesRegex(pt.rt.Blocked,'context differs'):pt.prepare('normal','test')

if __name__=='__main__':unittest.main()
