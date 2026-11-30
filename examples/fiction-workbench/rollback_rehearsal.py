"""Local synthetic rehearsal only: not a DeerFlow Project rollback feature."""
import copy
import difflib
import fcntl
import json
import os
from pathlib import Path
import tempfile

from simulate import FIXTURES, section


class Conflict(Exception):
    pass


class Sandbox:
    def __init__(self, root):
        self.root = Path(root)
        self.path = self.root / 'history.json'
        self.lock = self.root / 'history.lock'

    def transact(self, operation):
        with self.lock.open('a+') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            data = json.loads(self.path.read_text()) if self.path.exists() else None
            result, updated = operation(data)
            if updated is not None:
                fd, name = tempfile.mkstemp(dir=self.root, prefix='.history-')
                try:
                    with os.fdopen(fd, 'w') as out:
                        json.dump(updated, out, indent=2, ensure_ascii=False)
                    os.replace(name, self.path)
                finally:
                    if os.path.exists(name):
                        os.unlink(name)
            return result

    def initialize(self, content):
        def op(data):
            if data is not None:
                raise Conflict('already initialized')
            return 'r1', {'revisions': [{'id': 'r1', 'content': content, 'reason': 'initial'}], 'proposals': []}
        return self.transact(op)

    def snapshot(self):
        return self.transact(lambda data: (copy.deepcopy(data), None))

    def review_queue(self):
        data = self.snapshot()
        current = data['revisions'][-1]['id']
        return [dict(p, review_state=('reviewable' if p['baseline'] == current else 'needs comparison'))
                for p in data['proposals'] if p['status'] == 'pending']

    def propose(self, baseline, changes, affected, question):
        def op(data):
            if data['revisions'][-1]['id'] != baseline:
                raise Conflict('proposal baseline changed')
            current = data['revisions'][-1]['content']
            if not changes or not set(changes) <= set(current):
                raise ValueError('changes must name existing anchors')
            proposal = {'id': f'p{len(data["proposals"])+1}', 'baseline': baseline, 'changes': changes,
                        'affected': affected, 'question': question, 'status': 'pending'}
            data['proposals'].append(proposal)
            return copy.deepcopy(proposal), data
        return self.transact(op)

    def preview(self, proposal):
        data = self.snapshot()
        base = next(r for r in data['revisions'] if r['id'] == proposal['baseline'])['content']
        parts = []
        for anchor, new in proposal['changes'].items():
            parts.extend(difflib.unified_diff(base[anchor].splitlines(), new.splitlines(), fromfile=anchor + ' before', tofile=anchor + ' candidate', lineterm=''))
        return '\n'.join(parts) + '\nAffected: ' + ', '.join(proposal['affected'])

    def accept(self, proposal_id, *, approved=False):
        def op(data):
            proposal = next(p for p in data['proposals'] if p['id'] == proposal_id)
            if not approved:
                return 'not approved; unchanged', None
            if proposal['status'] != 'pending' or data['revisions'][-1]['id'] != proposal['baseline']:
                raise Conflict('proposal is stale or already accepted; no write')
            content = copy.deepcopy(data['revisions'][-1]['content'])
            content.update(proposal['changes'])
            revision = f'r{len(data["revisions"])+1}'
            data['revisions'].append({'id': revision, 'content': content, 'reason': f'accepted {proposal_id}'})
            proposal['status'] = 'accepted'
            proposal['accepted_revision'] = revision
            return revision, data
        return self.transact(op)

    def restore(self, target, *, expected_current):
        def op(data):
            if data['revisions'][-1]['id'] != expected_current:
                raise Conflict('current revision changed since review; no restore')
            source = next(r for r in data['revisions'] if r['id'] == target)
            revision = f'r{len(data["revisions"])+1}'
            data['revisions'].append({'id': revision, 'content': copy.deepcopy(source['content']), 'reason': f'restored {target} from {expected_current}'})
            return revision, data
        return self.transact(op)


def initial():
    index = (FIXTURES / 'current-index.md').read_text()
    draft = (FIXTURES / 'current-draft.md').read_text()
    return {'P-01': section(draft, 'P-01'), 'P-02': section(draft, 'P-02'), 'P-03': section(draft, 'P-03'),
            'CH-01': section(index, 'CH-01'), 'S-01': section(index, 'S-01'), 'Q-01': section(index, 'Q-01')}


def main():
    with tempfile.TemporaryDirectory(prefix='bell-house-rehearsal-') as root:
        s = Sandbox(root)
        print('SYNTHETIC REHEARSAL — local sandbox, no DeerFlow rollback or model')
        s.initialize(initial())
        original = s.snapshot()['revisions'][-1]['content']
        rhythm = s.propose('r1', {'P-02': original['P-02'].replace('. ', ' — ', 1)}, ['P-01', 'P-02', 'P-03', 'S-01'], 'Does the pause change the inference?')
        print('\n[rhythm candidate]'); print(s.preview(rhythm)); print(s.accept(rhythm['id']))
        stale = s.propose('r1', {'P-02': 'Another candidate.'}, ['P-02'], 'Alternative pause?')
        print('Explicit simulated author approval:', s.accept(rhythm['id'], approved=True))
        try:
            s.accept(stale['id'], approved=True)
        except Conflict as exc:
            print('Stale proposal refusal:', exc)
        print('Restore prior content as new revision:', s.restore('r1', expected_current='r2'))
        print('r1 == r3 content:', s.snapshot()['revisions'][0]['content'] == s.snapshot()['revisions'][-1]['content'])
        print('Reopened after restore:', [(p['id'], p['review_state'], p['question']) for p in Sandbox(root).review_queue()])
        print('Compare old proposal against restored content:'); print(s.preview(stale))
        retry = s.propose('r3', stale['changes'], stale['affected'], stale['question'])
        print('New proposal on current baseline:', retry['id'])
        print('Explicit simulated author approval:', s.accept(retry['id'], approved=True))
        try:
            s.accept(stale['id'], approved=True)
        except Conflict as exc:
            print('Old proposal remains refused:', exc)
        # Separate reveal-order exercise: event sequence and manuscript stay fixed.
        current = s.snapshot()['revisions'][-1]['content']
        old = 'Reveal order: the damaged stair and key appear first; the unmoving bolt follows; only then does the witness\'s lamp appear.'
        new = 'Reveal order: the witness\'s lamp appears first; then the damaged stair and key; the unmoving bolt follows.'
        reveal = s.propose('r4', {'S-01': current['S-01'].replace(old, new), 'CH-01': current['CH-01'] + ' Candidate reveal order is tracked in S-01.'}, ['CH-01', 'S-01', 'P-01', 'P-02', 'P-03', 'Q-01'], 'Would the lamp first change the question?')
        print('\n[reveal candidate; events and paragraph text held fixed]'); print(s.preview(reveal))
        print('Reopened pending:', [(p['id'], p['review_state'], p['question']) for p in Sandbox(root).review_queue()])
        print('Explicit simulated author approval:', s.accept(reveal['id'], approved=True))
        try:
            s.restore('r1', expected_current='r4')
        except Conflict as exc:
            print('Concurrent-change refusal:', exc)


if __name__ == '__main__':
    main()
