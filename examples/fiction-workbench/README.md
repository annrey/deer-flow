# Fiction workbench example

Use this [optional workflow](../../docs/guide/fiction-workbench.md) for a Project spanning a book, its volumes, and its newest revisions. This example does not need a custom extension.

## Start with the question

Choose the relevant scale and action in the [workbench guide](../../docs/guide/fiction-workbench.md#choose-a-starting-point). For a concrete path, read [P-02 and its neighbors](fixtures/current-draft.md), then follow S-01 → CH-01 → V-01 → B-01 in the [current index](fixtures/current-index.md); Q-01 records an open consequence. Ask for a diagnosis, a candidate comparison, or a handoff explicitly. For a local, deterministic demonstration run the offline rehearsal below; it is not an agent or model session.

## Package and try

From the repository root, with Python and PyYAML available:

```bash
out="$(mktemp -d)"
python skills/public/skill-creator/scripts/package_skill.py \
  examples/fiction-workbench/fiction-workbench "$out"
python -m zipfile -t "$out/fiction-workbench.skill"
```

In a private, authorized scratch Project, import the resulting archive through **Capability Center → Skills → Community → Install .skill**. Use a new project and confirm approved provider routing before sending any prompts. Copy the instructions from [the fixture](fixtures/scenarios.md#project-instructions). Upload the two shelf files: [current-index](fixtures/current-index.md) and [current-draft](fixtures/current-draft.md). The retired excerpt in the runbook is for the old-thread context only. Do not add it to the active shelf.

Invoke the feature with `/fiction-workbench` before a prompt. Run the [acceptance scenarios](fixtures/scenarios.md) in order using only the fictional inputs. The expected observations are review criteria, not actual outputs.

See the [implementation plan](../../docs/guide/fiction-workbench-plan.md) for stages and stop conditions. Keep live data, provider credentials, and generated archives out of the checkout.

## Offline deterministic rehearsal

From the repository root, without credentials, network access, or a model:

```bash
python -m unittest discover -s examples/fiction-workbench -p 'test_simulate.py' -v
python examples/fiction-workbench/simulate.py
cd backend && .venv/bin/python -m pytest tests/test_project_document_tools.py -q
```

The [sample replay](simulation-replay.txt) is generated from the fixtures by `simulate.py`. It is a deliberately narrow deterministic harness, not an installed Skill, agent conversation, model response, or creative-quality evaluation. Its dependency questions and reading observation are test scaffolding. It requires an actual fixture read and matching revision before using R-01; missing or conflicting sources stop dependent actions. The Project tool suite separately exercises real repository and document-tool components, including the Bell House fixtures, without a model. The authenticated HTTP shelf checks and the blocked production Skill installation are recorded in the [acceptance receipt](acceptance-2026-11-30.md). None of these tests bypasses or satisfies installation security review.

### Rehearse a decision and restoration

Run `python examples/fiction-workbench/rollback_rehearsal.py` for the [sample replay](rollback-replay.txt), then `python -m unittest discover -s examples/fiction-workbench -p 'test_*.py' -v`. The rehearsal creates and removes a temporary synthetic sandbox; it never edits the shelf or source fixtures. A rhythm proposal affects P-02 while listing its neighbors; a separate reveal-order proposal changes the chapter/scene sketch while leaving events and paragraph text fixed. Approval and restoration are simulated, with stale-baseline checks and snapshots. Its single-file lock protects only participants using this rehearsal's protocol; it is not a production storage or security guarantee.

This branch is an overlay on PR #1 (`codex/fiction-workbench`); it can be reviewed or discarded independently. After any merge, reverse a committed code change with a normal revert commit, not history rewriting. Git rollback is separate from the manuscript restoration demonstrated here.
