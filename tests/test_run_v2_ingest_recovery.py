"""Resource accounting and exact rejected-artifact recovery; synthetic only."""
import copy
from unittest import mock
from test_run_v2 import Mechanics, rt


class IngestRecovery(Mechanics):
    def rejected_duplicate_passage(self):
        self.qualified()
        state = rt.load(self.run)
        case = state['cases']['cases'][0]
        extra = copy.deepcopy(case['evidence'][0])
        extra.update(id='e-offer-passage', locator=extra['locator'] + ' ; lines 20 and 115')
        case['evidence'].append(extra)
        case['claims'][0]['deps'].append(extra['id'])
        rt.store(self.run, 'cases.json', state['cases'])
        def actual_two_resources(output, packet, state):
            output['usage']['open_attempts'] = 2
        # Reproduce the old validator against a valid two-page, three-locator report.
        with mock.patch.object(rt, 'source_resource', side_effect=lambda locator: locator):
            with self.assertRaisesRegex(rt.Blocked, 'exceed reported'):
                self.invoke('source-checker', mutate_output=actual_two_resources)
        return self.root / 'work/active/source-checker'

    def test_same_resource_counts_once_without_changing_exact_source_checks(self):
        self.rejected_duplicate_passage()
        before = rt.load(self.run)['manifest']
        rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Fix resource-count validator')
        after = rt.load(self.run)['manifest']
        self.assertEqual(len(before['invocations']), len(after['invocations']))
        self.assertEqual(rt.remaining_budget(before), rt.remaining_budget(after))
        self.assertEqual(after['invocations'][-1]['disposition'], 'ingested')
        self.assertEqual(after['invocations'][-1]['revalidation']['previous_receipt']['disposition'], 'rejected')
        self.assertTrue(list((self.run/'revisions').glob('rejected-*.json')))
        self.assertTrue(rt.source_ready(self.run, rt.load(self.run), 'd-offer'))

    def test_revalidation_rejects_changed_output(self):
        slot = self.rejected_duplicate_passage()
        output = rt.read(slot/'output.json')
        output['limits'].append('Changed worker artifact')
        self.write(slot/'output.json', output)
        with self.assertRaisesRegex(rt.Blocked, 'unchanged rejected packet and output'):
            rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Retry')

    def test_revalidation_rejects_changed_receipt(self):
        self.rejected_duplicate_passage()
        receipt = rt.read(self.root/'receipt.json')
        receipt['completed_at'] = '2026-12-07T00:00:00Z'
        self.write(self.root/'receipt.json', receipt)
        with self.assertRaisesRegex(rt.Blocked, 'original receipt and usage'):
            rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Retry')

    def test_revalidation_rechecks_current_target_versions(self):
        self.rejected_duplicate_passage()
        state = rt.load(self.run)
        state['cases']['cases'][0]['claims'][0]['limits'] = 'Changed scope'
        rt.store(self.run, 'cases.json', state['cases'])
        with self.assertRaisesRegex(rt.Blocked, 'Prepared target is stale'):
            rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Retry')

    def test_successful_invocation_cannot_be_revalidated(self):
        self.rejected_duplicate_passage()
        slot = self.root/'work/active/source-checker'
        packet, output = rt.read(slot/'packet.json'), rt.read(slot/'output.json')
        rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Fix validator')
        self.write(slot/'packet.json', packet)
        self.write(slot/'output.json', output)
        with self.assertRaisesRegex(rt.Blocked, 'Only a recorded rejected invocation'):
            rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Replay')

    def test_different_resources_still_require_separate_opens(self):
        self.qualified()
        def undercount(output, packet, state):
            output['usage']['open_attempts'] = 1
        with self.assertRaisesRegex(rt.Blocked, 'exceed reported'):
            self.invoke('source-checker', mutate_output=undercount)

    def test_resource_identity_keeps_distinct_query_strings(self):
        self.assertEqual(rt.source_resource('https://example.org/page#terms ; lines 1-3'), 'https://example.org/page')
        self.assertNotEqual(rt.source_resource('https://example.org/page?v=1'), rt.source_resource('https://example.org/page?v=2'))

    def test_revalidation_does_not_waive_failed_source_checks(self):
        self.qualified()
        def failed_source(review):
            for check in review['checked_sources']:
                check['retrieval'] = 'failed'
        with self.assertRaisesRegex(rt.Blocked, 'cannot pass current independent verification'):
            self.invoke('source-checker', mutate_review=failed_source)
        before = rt.load(self.run)['manifest']
        with self.assertRaisesRegex(rt.Blocked, 'cannot pass current independent verification'):
            rt.ingest(self.run, 'source-checker', self.root/'receipt.json', retry_rejected='Cannot waive failed retrieval')
        self.assertEqual(before, rt.load(self.run)['manifest'])


def load_tests(loader, tests, pattern):
    return __import__('unittest').TestSuite(IngestRecovery(name) for name in IngestRecovery.__dict__ if name.startswith('test_'))
