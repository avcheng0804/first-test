"""Deterministic demo-gate tests; simulated replies are not real user decisions."""
import unittest
from test_run_v2 import Mechanics, rt


class DemoGates(Mechanics):
    def setUp(self):
        super().setUp()
        state = rt.load(self.run)
        state['manifest']['review_mode'] = 'interactive'
        rt.commit(self.run, state)

    def event(self, gate, target, choice, origin='user', **changes):
        state = rt.load(self.run)
        role = 'reconciliation-reviewer' if gate == 'tracker' else 'qualification-reviewer'
        record = {'mode': 'fixture', 'reply_origin': origin, 'gate': gate,
                  'target_id': target, 'decision': choice, 'reply': choice.replace('_', ' '),
                  'attribution': 'Synthetic test harness simulating a user reply',
                  'host_event_ref': 'unit-test-reply', 'observed_at': '2026-12-11',
                  'displayed_scope': 'Synthetic displayed decision',
                  'fingerprint': rt.target_fp(state, role, target)}
        record.update(changes)
        return self.write(self.root / 'demo-event.json', record)

    def test_two_gates_wait_and_reject_scripted_replies(self):
        self.checked()
        with self.assertRaises(rt.Blocked):
            rt.prepare(self.run, 'tracker-reviewer')
        for target in ('d-offer', 'd-award'):
            for origin in (None, 'scripted'):
                before = (self.run / 'human-decisions.jsonl').read_bytes()
                with self.assertRaisesRegex(rt.Blocked, 'observed user reply'):
                    rt.human(self.run, self.event('source', target, 'evidence_matches', origin))
                self.assertEqual(before, (self.run / 'human-decisions.jsonl').read_bytes())
            rt.human(self.run, self.event('source', target, 'evidence_matches'))
            if target == 'd-offer':
                self.assertFalse(rt.gate_current(self.run, rt.load(self.run), 'source', 'd-award'))
        rt.prepare(self.run, 'tracker-reviewer')
        packet = rt.read(self.root / 'work/active/tracker-reviewer/packet.json')
        self.assertTrue(all(x['reply_origin'] == 'user' for x in packet['inputs']['source_approvals']))
        rt.abandon(self.run, 'tracker-reviewer')
        self.invoke('tracker-reviewer', self.reconciliation([self.proposal()]))
        self.invoke('reconciliation-reviewer')
        self.assertFalse(rt.status(self.run)['proposals'][0]['accepted'])
        for origin in (None, 'scripted'):
            with self.assertRaisesRegex(rt.Blocked, 'observed user reply'):
                rt.human(self.run, self.event('tracker', 'proposal-one', 'accept', origin))
        with self.assertRaisesRegex(rt.Blocked, 'mapped demo decision'):
            rt.human(self.run, self.event('tracker', 'proposal-one', 'accept',
                                         mappings=[{'reply_origin': 'scripted'}]))
        rt.human(self.run, self.event('tracker', 'proposal-one', 'accept'))
        self.assertTrue(rt.status(self.run)['proposals'][0]['accepted'])
        self.assertEqual(rt.status(self.run)['mode'], 'fixture')

    def test_user_origin_does_not_bypass_review_or_change_data_mode(self):
        self.qualified()
        with self.assertRaises(rt.Blocked):
            rt.human(self.run, self.event('source', 'd-offer', 'evidence_matches'))
        self.assertEqual((self.run / 'human-decisions.jsonl').read_text(), '')
        self.invoke('source-checker')
        self.invoke('qualification-reviewer')
        with self.assertRaisesRegex(rt.Blocked, 'Fixture human events'):
            rt.human(self.run, self.event('source', 'd-offer', 'evidence_matches', mode='real'))

    def test_ambiguous_and_stale_user_replies_still_cannot_approve(self):
        self.checked()
        with self.assertRaisesRegex(rt.Blocked, 'Ambiguous reply'):
            rt.human(self.run, self.event('source', 'd-offer', 'evidence_matches',
                                         reply='Evidence matches if registration is confirmed'))
        with self.assertRaisesRegex(rt.Blocked, 'stale or different'):
            rt.human(self.run, self.event('source', 'd-offer', 'evidence_matches', fingerprint='old-version'))
        self.assertEqual((self.run / 'human-decisions.jsonl').read_text(), '')


def load_tests(loader, tests, pattern):
    return unittest.TestSuite(DemoGates(name) for name in DemoGates.__dict__ if name.startswith('test_'))
