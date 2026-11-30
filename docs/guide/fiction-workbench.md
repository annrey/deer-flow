# Fiction workbench

This opt-in example supports a long manuscript from series planning to close reading. DeerFlow Projects supply shared instructions and source documents; one user-selected Skill helps decide what to read and how far to change. The author still decides what becomes part of the story. No backend extension, vector database, background agent, or new tool is required.

## Organize the work at three scales

| Scale | Working material | Decisions to keep visible |
| --- | --- | --- |
| Book or series | A sparse story map and stable anchors for events, characters, factions, and rules | What changes across volumes; what happened versus when a narrator or character finds out. Leave distant events unresolved where useful. |
| Volume | Opening situation, linked turning points, ending candidates, and outgoing consequences | Who chooses what, who must react, and what cannot be restored. A chapter discovery can send you back here. |
| Chapter, scene, and passage | A short scene sketch, optional inspiration notes, and original/candidate comparisons | Where the chapter starts, what changes, which viewpoint knows what, and the paragraph or scene boundary that carries the effect. |

Maintain a current-source index and an author decision record. Use stable IDs independent of chapter numbering. The index points to document revision and heading or paragraph anchor; it is not a substitute for reading the passage. Mark material as current, candidate, retired, or external. A candidate being discussed or used in a trial edit does not promote it. Keep the old version when changing the index.

## Work from the actual request

- **Explore:** start with the creative question and the best existing material. Compare alternatives through their consequences, not by filling out a universal template. Discoveries can revise the outline.
- **Find inspiration:** start from a concrete gap. Revisit material already in the story, consult primary sources where relevant, or read a comparable craft example. Separate source fact, interpretation, and possible adaptation. Keep links and brief notes, not copied sites or books.
- **Read or revise:** read the selected passage and its immediate neighbors. For discussion, report the moment where the reading changes and preserve the text. For an explicitly requested trial edit, compare the original with a bounded candidate. Reread across the join; a sentence that improves in isolation can still break the scene.
- **Handoff:** record the current revision, relevant anchor, last accepted decision, unresolved question, and next action. Read the current shelf entry again in a new or resumed conversation. Do not treat attached copies, memory, or search snippets as current source.

Handle ordinary paragraphing, intentional scene breaks, and chapter boundaries separately. Compare reveal order and page rhythm in separate passes: hold events fixed while changing the order; hold words fixed while trying paragraph/white-space changes. Screen wrapping is presentation, not a paragraph boundary. Keep creative judgment with the author rather than converting style to quotas.

## Operating boundary

Use the [Project document shelf](projects.md) for selected working sources, and the [Skills interface](skills-and-tools.md) to activate the packaged example. Project indexing and manually attached copies have different lifecycles. Turning off automatic fact extraction does not remove facts already stored; inspect those separately. Confirm the enabled model receives only approved material, including any content used by automatic summaries. A Skill's instructions do not enforce tool access. Use a bounded Agent configuration and approval controls when stronger enforcement is needed.

Next: [Implementation and acceptance plan](fiction-workbench-plan.md). For the actual Skill, starter documents and synthetic verification material, see the [example folder](../../examples/fiction-workbench/).
