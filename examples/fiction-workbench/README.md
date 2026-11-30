# Fiction workbench example

Use this [optional workflow](../../docs/guide/fiction-workbench.md) for a Project spanning a book, its volumes, and its newest revisions. This example has no runnable scripts and does not need a custom extension.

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
