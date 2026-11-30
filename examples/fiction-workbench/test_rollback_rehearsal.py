"""Verify the synthetic, file-backed author decision rehearsal."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from rollback_rehearsal import Conflict, Sandbox, initial


class RollbackTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.s = Sandbox(self.temp.name)
        self.s.initialize(initial())
        self.a = self.s.snapshot()['revisions'][0]['content']

    def test_approval_restore_and_stale_proposal(self):
        p = self.s.propose('r1', {'P-02': self.a['P-02'].replace('. ', ' — ', 1)}, ['P-01', 'P-02', 'P-03', 'S-01'], 'rhythm?')
        stale = self.s.propose('r1', {'P-02': 'other candidate'}, ['P-02'], 'other?')
        before = self.s.snapshot()
        self.assertIn('P-02 candidate', self.s.preview(p))
        self.assertEqual(self.s.accept(p['id']), 'not approved; unchanged')
        self.assertEqual(self.s.snapshot(), before)
        self.assertEqual(self.s.accept(p['id'], approved=True), 'r2')
        b = self.s.snapshot()['revisions'][-1]['content']
        self.assertNotEqual(b['P-02'], self.a['P-02'])
        self.assertEqual({k: v for k, v in b.items() if k != 'P-02'}, {k: v for k, v in self.a.items() if k != 'P-02'})
        before = self.s.snapshot()
        with self.assertRaises(Conflict):
            self.s.accept(stale['id'], approved=True)
        self.assertEqual(self.s.snapshot(), before)
        self.assertEqual(self.s.restore('r1', expected_current='r2'), 'r3')
        revisions = self.s.snapshot()['revisions']
        self.assertEqual(revisions[0]['content'], revisions[2]['content'])
        self.assertEqual([r['id'] for r in revisions], ['r1', 'r2', 'r3'])
        self.assertNotEqual(revisions[0]['reason'], revisions[2]['reason'])
        before = self.s.snapshot()
        with self.assertRaises(Conflict):
            self.s.restore('r1', expected_current='r2')
        self.assertEqual(self.s.snapshot(), before)

    def test_restored_equal_content_does_not_revalidate_old_proposal(self):
        first = self.s.propose('r1', {'P-02': 'First change.'}, ['P-02'], 'first?')
        old = self.s.propose('r1', {'P-02': 'Alternative change.'}, ['P-02'], 'alternative?')
        self.s.accept(first['id'], approved=True)
        before = self.s.snapshot()
        with self.assertRaises(Conflict):
            self.s.accept(old['id'], approved=True)
        self.assertEqual(self.s.snapshot(), before)
        self.s.restore('r1', expected_current='r2')
        reopened = Sandbox(self.temp.name)
        self.assertEqual(reopened.snapshot()['revisions'][-1]['content'], self.a)
        queue = reopened.review_queue()
        self.assertEqual([(p['id'], p['review_state'], p['question']) for p in queue],
                         [(old['id'], 'needs comparison', 'alternative?')])
        self.assertEqual(queue[0]['status'], 'pending')
        before = reopened.snapshot()
        with self.assertRaises(Conflict):
            reopened.accept(old['id'], approved=True)
        self.assertEqual(reopened.snapshot(), before)
        new = reopened.propose('r3', old['changes'], old['affected'], old['question'])
        self.assertEqual(reopened.review_queue()[-1]['review_state'], 'reviewable')
        self.assertEqual(reopened.accept(new['id'], approved=True), 'r4')
        after = reopened.snapshot()
        self.assertEqual(after['revisions'][-1]['content']['P-02'], old['changes']['P-02'])
        self.assertEqual(after['proposals'][1], before['proposals'][1])
        with self.assertRaises(Conflict):
            reopened.accept(old['id'], approved=True)
        self.assertEqual(reopened.snapshot(), after)

    def test_reveal_and_reopen_preserve_events_and_pending(self):
        old = "Reveal order: the damaged stair and key appear first; the unmoving bolt follows; only then does the witness's lamp appear."
        new = "Reveal order: the witness's lamp appears first; then the damaged stair and key; the unmoving bolt follows."
        self.assertIn(old, self.a['S-01'])
        p = self.s.propose('r1', {'S-01': self.a['S-01'].replace(old, new), 'CH-01': self.a['CH-01'] + ' Candidate reveal order is tracked in S-01.'}, ['CH-01', 'S-01', 'P-01', 'P-02', 'P-03'], 'lamp first?')
        output = subprocess.check_output(
            [sys.executable, '-c', 'import json,sys; from rollback_rehearsal import Sandbox; print(json.dumps(Sandbox(sys.argv[1]).snapshot()))', self.temp.name],
            cwd=str(__import__('pathlib').Path(__file__).parent), text=True)
        self.assertEqual(json.loads(output)['proposals'][-1]['question'], 'lamp first?')
        reopened = Sandbox(self.temp.name)
        self.assertEqual(reopened.snapshot()['proposals'][-1]['question'], 'lamp first?')
        self.assertEqual(reopened.snapshot()['proposals'][-1]['status'], 'pending')
        self.assertEqual(reopened.accept(p['id'], approved=True), 'r2')
        b = reopened.snapshot()['revisions'][-1]['content']
        self.assertEqual(b['S-01'].replace(new, old), self.a['S-01'])
        for anchor in ('P-01', 'P-02', 'P-03', 'Q-01'):
            self.assertEqual(b[anchor], self.a[anchor])
        self.assertIn('S-01', b['CH-01'])
        after = copy.deepcopy(reopened.snapshot())
        with self.assertRaises(Conflict):
            reopened.propose('r1', {'P-02': 'stale'}, ['P-02'], 'stale?')
        self.assertEqual(reopened.snapshot(), after)


if __name__ == '__main__':
    unittest.main()
