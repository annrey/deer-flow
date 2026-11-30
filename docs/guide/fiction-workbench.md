# Fiction workbench

This opt-in example supports a long manuscript from series planning to close reading. DeerFlow Projects supply shared instructions and source documents; one user-selected Skill helps decide what to read and how far to change. The author still decides what becomes part of the story. No backend extension, vector database, background agent, or new tool is required.

## Choose a starting point

Start wherever the question is: a book choice, a chapter arrangement, or a single paragraph. The following are prompts for the minimum useful context, not mandatory forms. An unknown parent is a reason to name the gap, not to invent one. Read cited revisions and anchors rather than relying on an index summary.

| Scale | Need and read | Useful output | Return upward when |
| --- | --- | --- | --- |
| Book | The central promise or question; read the current book spine and decisions. | A few consequences or competing directions, marked candidate until accepted. | A volume's choice no longer serves the promise. |
| Volume | Opening, turning choice and unsettled outcome; read the book spine and current volume sketch. | A causal route and outgoing consequences, including unresolved endings. | A chapter changes a turning choice or makes its setup impossible. |
| Chapter | Entry, exit and change in the reader's question; read the volume turn and relevant scene sketches. | A provisional sequence of scenes and reveal order. | The scene's outcome changes the chapter turn or exposes missing volume setup. |
| Scene | Viewpoint, immediate aim, obstacle and consequence; read neighboring scenes, relevant relationships and rules. | A short event/reveal sketch, or a diagnosed gap. | The actual action changes the chapter's causal or reveal sequence. |
| Paragraph | Selected original and neighbors; read its scene aim, event and reveal context. | A precise reading observation; only on explicit request, an original/candidate comparison. | The issue comes from action, knowledge or timing rather than local wording. |

For a concrete round trip, start with [Bell House P-02](../../examples/fiction-workbench/fixtures/current-draft.md): its [current index](../../examples/fiction-workbench/fixtures/current-index.md) links S-01 → CH-01 → V-01 → B-01. Read R-01 before answering about the independent witness or emergency exceptions. P-02 might invite a premature inference: Q-01 records the possibility and the affected scene, chapter, volume and book questions as pending. It does not rewrite the rule or choose an ending. Trace back down before applying an author-approved change.

Keep a compact current-source index and author decisions with stable IDs independent of chapter numbering. Point to revisions and anchors; mark current, candidate, retired, external, and unresolved conflicts distinctly. Track a relationship only as far as its evidence supports it; connect world rules to their source and affected choices, and connect a planted detail to a proposed reveal without claiming the payoff is accepted. When current sources conflict or a referenced revision is unavailable, report **Unknown**, identify the missing link, and stop dependent drafting. Keep the old version when the author changes a decision.

## Work from the actual request

- **Explore:** start with the creative question and the best existing material. Compare alternatives through their consequences, not by filling out a universal template. Discoveries can revise the outline.
- **Find inspiration:** start from a concrete gap. Revisit material already in the story, consult primary sources where relevant, or read a comparable craft example. Separate source fact, interpretation, and possible adaptation. Keep links and brief notes, not copied sites or books.
- **Read or revise:** read the selected passage and its immediate neighbors. For discussion, report the moment where the reading changes and preserve the text. For an explicitly requested trial edit, compare the original with a bounded candidate. Reread across the join; a sentence that improves in isolation can still break the scene.
- **Handoff:** record the current revision, relevant anchor, last accepted decision, unresolved question, and next action. Read the current shelf entry again in a new or resumed conversation. Do not treat attached copies, memory, or search snippets as current source.

Handle ordinary paragraphing, intentional scene breaks, and chapter boundaries separately. Compare reveal order and page rhythm in separate passes: hold events fixed while changing the order; hold words fixed while trying paragraph/white-space changes. Screen wrapping is presentation, not a paragraph boundary. Keep creative judgment with the author rather than converting style to quotas.

## Operating boundary

Use the [Project document shelf](projects.md) for selected working sources, and the [Skills interface](skills-and-tools.md) to activate the packaged example. Project indexing and manually attached copies have different lifecycles. Turning off automatic fact extraction does not remove facts already stored; inspect those separately. Confirm the enabled model receives only approved material, including any content used by automatic summaries. A Skill's instructions do not enforce tool access. Use a bounded Agent configuration and approval controls when stronger enforcement is needed.

Next: [Implementation and acceptance plan](fiction-workbench-plan.md). For the actual Skill, starter documents and synthetic verification material, see the [example folder](../../examples/fiction-workbench/).

## Try a reversible comparison

When a draft and outline disagree, reverse-outline the actual page first ([Writing Excuses 12.26](https://writingexcuses.com/12-26-qa-on-outlining-and-discovery-writing/)). If the problem is revelation, hold the events fixed and compare the reader's information order ([Writing Excuses 21.22](https://writingexcuses.com/21-22-the-order-of-the-telling/)). If the problem is rhythm, hold the words fixed and compare punctuation or spacing separately ([Writing Excuses 12.14](https://writingexcuses.com/12-14-controlling-pacing-with-structure/)). When a scene does not lead to the next, inspect the action's result and the character's reaction and choice ([K.M. Weiland](https://www.helpingwritersbecomeauthors.com/how-to-structure-scenes/)); this is a diagnostic, not a required scene template.

The [synthetic rollback rehearsal](../../examples/fiction-workbench/rollback-replay.txt) shows a pending proposal, affected anchors and an explicit simulated decision. It retains each snapshot, refuses stale proposals and concurrent-change restores, and restores prior content as a new revision. These snapshot and approval rules are this example's engineering design, not claims made by the craft sources. They are not an existing DeerFlow Project rollback feature; a reveal-order sketch is not a manuscript edit.
