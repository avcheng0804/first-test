"""Keep the source-check packet contract aligned with exact runtime source identity."""
import unittest
from test_run_v2 import Mechanics, rt

class PacketContract(Mechanics):
    def test_source_contract_binds_current_canonical_locators(self):
        self.qualified()
        state=rt.load(self.run)
        # Passage suffixes are part of canonical identity even when pages coincide.
        state['cases']['cases'][0]['evidence'][0]['locator'] += '; Status and Access route paragraphs'
        rt.store(self.run,'cases.json',state['cases'])
        rt.prepare(self.run,'source-checker')
        packet=rt.read(self.root/'work/active/source-checker/packet.json')
        contract=packet['output_contract']['json_schema']['$defs']['check']
        bound={x['if']['properties']['evidence_id']['const']:x['then']['properties']['locator']['const'] for x in contract['allOf']}
        self.assertEqual(bound,{'e-offer':'https://example.org/aurora/current-offer; Status and Access route paragraphs','e-award':'https://example.org/estuary/award'})
        self.assertEqual(set(contract['properties']['evidence_id']['enum']),set(bound))
        self.assertNotIn('fixture filename',bound['e-offer'])
        rt.abandon(self.run,'source-checker')
        state=rt.load(self.run)
        state['cases']['cases'][0]['evidence'][0]['locator']='https://example.org/aurora/revised'
        rt.store(self.run,'cases.json',state['cases'])
        rt.prepare(self.run,'source-checker')
        revised=rt.read(self.root/'work/active/source-checker/packet.json')
        fresh=revised['output_contract']['json_schema']['$defs']['check']['allOf']
        self.assertIn('https://example.org/aurora/revised',str(fresh))
        self.assertNotIn('Status and Access route paragraphs',str(fresh))

    def test_reasoning_and_tracker_packets_do_not_gain_fixture_retrieval(self):
        self.source_passes()
        state=rt.load(self.run)
        state['manifest']['fixture_public_sources']={'mode':'offline_fixture','pages':[{'body':'PUBLIC_FIXTURE_CORPUS_MARKER'}]}
        rt.store(self.run,'manifest.json',state['manifest'])
        for role in ('qualification-reviewer','tracker-reviewer'):
            rt.prepare(self.run,role)
            packet=rt.read(self.root/'work/active'/role/'packet.json')
            self.assertNotIn('fixture_public_sources',packet['inputs'])
            self.assertNotIn('PUBLIC_FIXTURE_CORPUS_MARKER',str(packet))
            self.assertEqual(packet['remaining_budget']['role_open_attempts'],0)
            rt.abandon(self.run,role)

def load_tests(loader,tests,pattern):
    return unittest.TestSuite(PacketContract(name) for name in PacketContract.__dict__ if name.startswith('test_'))
