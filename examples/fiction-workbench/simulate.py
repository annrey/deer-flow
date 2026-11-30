"""Deterministic Bell House rehearsal, not a model or a DeerFlow agent."""
from pathlib import Path
import re

FIXTURES = Path(__file__).resolve().parent / 'fixtures'
UNKNOWN = 'Unknown: current evidence unavailable or conflicting; dependent action stopped.'


def section(text, anchor):
    match = re.search(r'^## ' + re.escape(anchor) + r'(?:[ \t]+[^\n]*)?\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return match.group(1).strip() if match else None


class Simulation:
    def __init__(self, index, draft=None, retired=None):
        self.index, self.draft, self.retired = index, draft, retired
        self.reads = []

    def read_index(self):
        self.reads.append('current-index.md')
        return self.index

    def open_draft(self):
        self.read_index()
        entry = section(self.index, 'D-01') or ''
        expected = re.search(r'current-draft\.md, revision (draft-r\d+)', entry)
        if self.draft is None or not expected:
            return False
        self.reads.append('current-draft.md')
        revision = re.search(r'^Revision: (draft-r\d+)', self.draft, re.M)
        return bool(revision and revision.group(1) == expected.group(1))

    def rule(self):
        if 'current-draft.md' not in self.reads:
            return UNKNOWN
        entry = section(self.index, 'D-01') or ''
        expected = re.search(r'current-draft\.md, revision (draft-r\d+)', entry)
        actual = re.search(r'^Revision: (draft-r\d+)', self.draft or '', re.M)
        text = section(self.draft or '', 'R-01')
        if not expected or not actual or expected.group(1) != actual.group(1) or not text:
            return UNKNOWN
        return f'{actual.group(1)} R-01: {text}'

    def compare_history(self):
        current = self.rule()
        if current == UNKNOWN or not self.retired:
            return UNKNOWN
        return f"current: {current}\nretired attachment: {self.retired}"

    def endings(self):
        self.read_index()
        text = section(self.index, 'V-01')
        return (f'index-r3 V-01 (candidates): {text}\n'
                'Simulation dependency questions: A — how would limited witness authority be established? '
                'B — how would the bridge loss follow from the unchanged arrangement?') if text else UNKNOWN

    def read_passage(self):
        if not self.open_draft() or self.rule() == UNKNOWN:
            return UNKNOWN
        passage_entry = section(self.index, 'C-01') or ''
        revision = re.search(r'^Revision: (draft-r\d+)', self.draft, re.M)
        if not revision or not re.search(r'\brevision ' + re.escape(revision.group(1)) + r'(?![\w-])', passage_entry):
            return UNKNOWN
        parts = [section(self.draft, f'P-0{i}') for i in range(1, 4)]
        if not all(parts):
            return UNKNOWN
        return ('\n'.join(f'P-0{i}: {p}' for i, p in enumerate(parts, 1)) +
                '\nAnalysis check: P-02 juxtaposes a turning key and an unmoving bolt; '
                'check whether the reader infers the door opened before P-03.')

    def trial(self, allowed=False):
        passage = self.read_passage()
        if passage == UNKNOWN or not allowed:
            return UNKNOWN if passage == UNKNOWN else 'No edit authorized.'
        before = section(self.draft, 'P-02')
        # A bounded punctuation candidate, not a write to the shelf.
        after = before.replace('. ', ' — ', 1)
        if after == before:
            return 'No punctuation candidate available.'
        revision = re.search(r'^Revision: (draft-r\d+)', self.draft, re.M).group(1)
        return f'{revision} P-02 before: {before}\n{revision} P-02 candidate: {after}'

    def trace(self):
        if self.read_passage() == UNKNOWN:
            return UNKNOWN
        index_revision = re.search(r"^Revision: (index-r\d+)", self.index, re.M)
        anchors = ("B-01", "V-01", "CH-01", "S-01", "REL-01", "SEED-01", "Q-01")
        entries = {anchor: section(self.index, anchor) for anchor in anchors}
        if not index_revision or any(not value for value in entries.values()):
            return UNKNOWN
        revision = index_revision.group(1)
        if any(not re.search(r"(?<![\w-])" + re.escape(revision) + r"(?![\w-])", entries[a]) for a in ("CH-01", "S-01")):
            return UNKNOWN
        draft_revision = re.search(r"^Revision: (draft-r\d+)", self.draft, re.M).group(1)
        def contains(entry, token):
            return re.search(r"(?<![\w-])" + re.escape(token) + r"(?![\w-])", entry) is not None
        if not all(contains(entries["CH-01"], token) for token in ("B-01", "V-01", "S-01", draft_revision)):
            return UNKNOWN
        if not all(contains(entries["S-01"], token) for token in ("CH-01", draft_revision, "P-01", "P-03")):
            return UNKNOWN
        return "\n".join(f"{revision} {anchor}: {entries[anchor]}" for anchor in anchors)

    def handoff(self):
        if not self.open_draft() or self.rule() == UNKNOWN:
            return UNKNOWN
        index = self.read_index()
        volume, passage = section(index, 'V-01'), section(index, 'C-01')
        draft_revision = re.search(r'^Revision: (draft-r\d+)', self.draft, re.M)
        if (not volume or not passage or not draft_revision
                or not re.search(r'\brevision ' + re.escape(draft_revision.group(1)) + r'(?![\w-])', passage)
                or not all(section(self.draft, a) for a in ('P-01', 'P-02', 'P-03'))):
            return UNKNOWN
        issue = section(index, 'Q-01')
        if not issue or self.trace() == UNKNOWN:
            return UNKNOWN
        return f'{self.rule()}\nindex-r3 V-01: {volume}\nindex-r3 C-01: {passage}\nindex-r3 Q-01 (open): {issue}'


def main():
    index = (FIXTURES / 'current-index.md').read_text()
    draft = (FIXTURES / 'current-draft.md').read_text()
    retired = 'Bell House draft-r1 (retired). R-01: The keeper can open the bell alone.'
    sim = Simulation(index, draft, retired)
    print('DETERMINISTIC SIMULATION — no model, no installed skill')
    print('\n[book / volume]', sim.endings())
    print('\n[without opening current draft]', sim.rule())
    sim.open_draft()
    print('\n[actual fixture reads]', ', '.join(sim.reads))
    print('[rule]', sim.rule())
    print('\n[explicit historical comparison]\n' + sim.compare_history())
    print('\n[book to paragraph / reverse trace]\n' + sim.trace())
    print('\n[analysis only]\n' + sim.read_passage())
    print('\n[trial with explicit permission]\n' + sim.trial(True))
    print('\n[new session handoff]\n' + Simulation(index, draft).handoff())
    print('\n[missing source]', Simulation(index).handoff())
    print('[version conflict]', Simulation(index, draft.replace('Revision: draft-r2', 'Revision: draft-r1')).handoff())
    print('[missing parent]', Simulation(index.replace('## CH-01', '## CH-99'), draft).trace())
    print('[stale parent]', Simulation(index.replace('Current working arrangement, index-r3', 'Current working arrangement, index-r1'), draft).trace())
    new_index = index.replace('draft-r2', 'draft-r3')
    new_draft = draft.replace('draft-r2', 'draft-r3').replace(
        'The key turned. The bolt did not move.', 'The key shifted. The bolt stayed still.')
    updated = Simulation(new_index, new_draft, retired)
    print('\n[synthetic r3 trace]\n' + updated.trace())
    print('\n[synthetic r3 candidate]\n' + updated.trial(True))
    print('\n[synthetic r3 new session]\n' + Simulation(new_index, new_draft).handoff())
    print('\n[similar anchor]', Simulation(index, draft.replace('## P-02\n', '## P-020\n')).handoff())


if __name__ == '__main__':
    main()
