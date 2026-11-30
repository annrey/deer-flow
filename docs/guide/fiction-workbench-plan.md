# Fiction workbench implementation plan

Status: installable example and acceptance fixtures are in scope. Live installation, provider verification, and use with private manuscripts are separate milestones.

| Milestone | Step | Exit evidence |
| --- | --- | --- |
| M0. Local package | Keep the workflow in one Markdown-only custom Skill. Ship the documentation, indexed methods, and synthetic inputs separately from the installed skill. | DeerFlow's bundled packager validates the frontmatter, and archive readback shows only the expected Skill and reference. No core or deployment edits. |
| M1. Isolated project | In an authorized instance, verify the installed revision, model route and project controls. Create a scratch Project, install the package through the Skills interface, upload only its synthetic fixtures and bind the example instructions. Leave skill evolution off; for the scratch test, disable automatic extraction/summaries where supported and inspect existing injected facts if reusing a Project. | The skill is visible and activates through the real conversation entry point. Project retrieval can read the indexed current document. Record the installed revision, model route and scope of observed behavior; do not record credentials. |
| M2. Whole-book workflow | Exercise book, volume and passage work from the example without requiring an individual scene pilot first. Test the four prompts in the fixture. | Alternatives remain candidates. A chapter or paragraph resumes from the current source with revision and anchor. A retired attachment cannot silently override it. Missing current material yields an explicit unknown or blocker; reading does not rewrite text. The authorized trial changes only its stated scope and preserves the original. |
| M3. Real author workspace | Only with the author's chosen sources and confirmed processing route, add the series map, the current volume plan, and the decision/index record to a real Project. Link only current or explicitly requested manuscript excerpts. | In a new conversation, recover an accepted decision and unresolved volume question from the selected material. A revision to the ending lists affected setup and scenes without overwriting them. Check what would be sent to the provider before enabling automatic summaries or web tools. |
| M4. Extend from observed friction | Add graph views or retrieval only if actual use shows that the index and shelf cannot locate material reliably. | Demonstrate an existing failure and compare a simpler fix first. Any added citation links back to actual source; no auto-promotion of canon. |

## Verification and rollback

Start with [the example runbook](../../examples/fiction-workbench/README.md). Record each result as passed, failed, blocked, or not run, together with input revision and how it was checked. Packaging success only proves packaging; a synthetic walkthrough is not evidence of good prose or a live model run.

If installation or activation fails, stop at that boundary. Do not compensate by increasing tool permissions, connecting a new provider, or uploading a real manuscript. Disable the example Skill or archive the scratch Project to roll back. Archiving retains read access; it is not deletion. Keep any pre-existing Project or draft intact.
