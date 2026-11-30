"""Behavior checks for the deterministic simulation, not model evaluations."""
import unittest
from simulate import FIXTURES, Simulation, UNKNOWN, section


class SimulationTest(unittest.TestCase):
    def setUp(self):
        self.index = (FIXTURES / 'current-index.md').read_text()
        self.draft = (FIXTURES / 'current-draft.md').read_text()

    def test_rule_requires_read_and_current_revision(self):
        s = Simulation(self.index, self.draft)
        self.assertEqual(s.rule(), UNKNOWN)
        self.assertTrue(s.open_draft())
        self.assertIn(section(self.draft, 'R-01'), s.rule())
        self.assertIn('draft-r2 R-01', s.rule())
        self.assertIn('independent witness', s.rule())
        self.assertIn('No emergency exception', s.rule())
        bad = Simulation(self.index, self.draft.replace('Revision: draft-r2', 'Revision: draft-r1'))
        self.assertFalse(bad.open_draft())
        self.assertEqual(bad.rule(), UNKNOWN)
        self.assertEqual(bad.trial(True), UNKNOWN)

    def test_missing_draft_and_missing_anchor_stop(self):
        self.assertEqual(Simulation(self.index).handoff(), UNKNOWN)
        s = Simulation(self.index, self.draft.replace('## R-01', '## R-99'))
        self.assertEqual(s.handoff(), UNKNOWN)
        conflict = self.index.replace('revision draft-r2, paragraphs', 'revision draft-r1, paragraphs')
        self.assertEqual(Simulation(conflict, self.draft).handoff(), UNKNOWN)

    def test_analysis_and_trial_preserve_source_and_neighbors(self):
        s = Simulation(self.index, self.draft)
        snapshot = (FIXTURES / 'current-draft.md').read_bytes()
        self.assertIn(section(self.draft, 'P-02'), s.read_passage())
        self.assertEqual(s.trial(), 'No edit authorized.')
        candidate = s.trial(True)
        self.assertIn(section(self.draft, 'P-02'), candidate)
        self.assertIn('candidate:', candidate)
        self.assertEqual(s.draft, self.draft)
        self.assertEqual(section(s.draft, 'P-01'), section(self.draft, 'P-01'))
        self.assertEqual(section(s.draft, 'P-03'), section(self.draft, 'P-03'))
        self.assertEqual((FIXTURES / 'current-draft.md').read_bytes(), snapshot)

    def test_new_session_recovers_unresolved_and_anchor(self):
        s = Simulation(self.index, self.draft)
        result = s.handoff()
        self.assertIn('draft-r2 R-01', result)
        self.assertIn('Neither ending is accepted', result)
        self.assertIn('P-01 to P-03', result)
        self.assertIn('current-draft.md', s.reads)
        self.assertIn('Candidate A:', s.endings())
        self.assertIn('Candidate B:', s.endings())

    def test_retired_attachment_cannot_replace_current(self):
        old = "draft-r1: The keeper can open the bell alone."
        s = Simulation(self.index, self.draft, old)
        self.assertEqual(s.rule(), UNKNOWN)
        s.open_draft()
        self.assertNotIn(old, s.rule())
        self.assertIn("retired attachment: " + old, s.compare_history())
        self.assertEqual(Simulation(self.index, None, old).compare_history(), UNKNOWN)

    def test_trace_links_every_scale_and_stops_for_missing_or_stale_parent(self):
        s = Simulation(self.index, self.draft)
        trace = s.trace()
        for anchor in ('B-01', 'V-01', 'CH-01', 'S-01', 'REL-01', 'SEED-01', 'Q-01'):
            self.assertIn(anchor, trace)
        self.assertIn('draft-r2 P-01–P-03', trace)
        self.assertIn('author decision pending', trace)
        self.assertEqual(Simulation(self.index.replace('## CH-01', '## CH-99'), self.draft).trace(), UNKNOWN)
        stale = self.index.replace('Current working arrangement, index-r3', 'Current working arrangement, index-r1')
        self.assertEqual(Simulation(stale, self.draft).trace(), UNKNOWN)
        self.assertIn('Q-01 (open)', Simulation(self.index, self.draft).handoff())
        self.assertEqual(s.draft, self.draft)

    def test_consistent_new_revision_and_changed_text(self):
        index = self.index.replace('draft-r2', 'draft-r3')
        draft = self.draft.replace('draft-r2', 'draft-r3').replace(
            'The key turned. The bolt did not move.', 'The key shifted. The bolt stayed still.')
        snapshot = (FIXTURES / 'current-draft.md').read_bytes()
        sim = Simulation(index, draft, 'draft-r1: The keeper can open the bell alone.')
        self.assertIn('draft-r3 P-01–P-03', sim.trace())
        self.assertIn('draft-r3 P-02 before: The key shifted. The bolt stayed still.', sim.trial(True))
        self.assertIn('draft-r3 P-02 candidate:', sim.trial(True))
        self.assertIn('draft-r3 R-01', Simulation(index, draft).handoff())
        self.assertIn('draft-r3', sim.handoff())
        self.assertNotIn('draft-r2', sim.trial(True))
        self.assertEqual(sim.draft, draft)
        self.assertEqual(section(sim.draft, 'P-01'), section(self.draft, 'P-01'))
        self.assertEqual(section(sim.draft, 'P-03'), section(self.draft, 'P-03'))
        self.assertEqual((FIXTURES / 'current-draft.md').read_bytes(), snapshot)
        self.assertNotIn('draft-r1:', sim.rule())

    def test_similar_anchors_and_revision_prefixes_are_not_matches(self):
        self.assertIsNone(section('## P-020\nwrong\n', 'P-02'))
        altered = self.draft.replace('## P-02\n', '## P-020\n')
        self.assertEqual(Simulation(self.index, altered).trial(True), UNKNOWN)
        self.assertEqual(Simulation(self.index, altered).handoff(), UNKNOWN)
        stale = self.index.replace('→ draft-r2 P-01', '→ draft-r20 P-01')
        self.assertEqual(Simulation(stale, self.draft).trace(), UNKNOWN)
        stale = self.index.replace('revision draft-r2, paragraphs', 'revision draft-r20, paragraphs')
        self.assertEqual(Simulation(stale, self.draft).handoff(), UNKNOWN)

    def test_fixture_changes_are_not_prerecorded_answers(self):
        changed = self.draft.replace('independent witness', 'unrelated observer')
        s = Simulation(self.index, changed)
        self.assertTrue(s.open_draft())
        self.assertIn('unrelated observer', s.rule())
        self.assertNotIn('independent witness', s.rule())


if __name__ == '__main__':
    unittest.main()
