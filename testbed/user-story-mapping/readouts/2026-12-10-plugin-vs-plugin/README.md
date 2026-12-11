# Plugin vs plugin, chapter 5 morning: what the differences teach

**Date:** December 10, 2026 · **Kind:** headless first look, one session each · **No scores, no winner**

## What we compared, and how

| | Jeff Patton's plugin | Dean Peters's plugin |
|---|---|---|
| Package | `story-mapping` v0.15.1 (Dec 7, latest), from his public repo | `storymap` v0.87, from the public repo at tag `v0.87` |
| Front door | "Use the story-mapping-guide skill." | "Use the user-story-mapping-workshop skill." |
| Turns | 8 | 5 |
| Take-home | None (it called the session practice and made no file) | A markdown map and an HTML sticky-note page ([`dean-storymap/`](dean-storymap/)) |

**The same for both:**
- Claude Code 2.1.345, Opus 5.5, subscription login with no API key, fresh sessions in empty folders outside any repository
- The plugin was loaded with `--plugin-dir`, with web fetching and search blocked, and `STORY_MAPPING_NO_COUNTING=1` set
- The same fixture ([chapter 5 backbone](../../scenarios/fixtures/morning-routine-backbone.md)) and the same three asks, one at a time: rushed, luxurious, two-week vacation

**Who played the person:** a separate Claude session with no tools, working from a fixed card. Its rules: state only the map's facts; say "not sure" to anything else; reveal two hidden facts (no hot water, working from home) only if asked about variations; pick the coach's recommendation. The driver script is [`drive.py`](drive.py), and the full transcripts are in each folder.

**Limits, stated plainly:**
- One run each, with an AI playing the person. This shows how each plugin *behaves*, not what a human *learns*.
- Both "people" deferred on preferences ("you decide"), so both coaches filled in details. That reflects the card, not either plugin.
- Neither coach asked about variations, so the hidden facts never came up.
- `--plugin-dir` is not a marketplace install; the install itself was not tested here.

**Deviations from the lab contract (recorded, not hidden):** `testbed/CLAUDE.md` and this suite's
`CLAUDE.md` (written Dec 6) call for in-app subagents rather than an external Claude CLI run, no AI
role-play of the person, a fixed page-1 readout format, and 0-3 ratings. This run follows Dean's
Dec 10 choices instead: plugin vs plugin (the Dec 7 reset), headless `claude -p` sessions that he
chose explicitly, and lessons without scores. The contract files need updating to match, or this
run should be read as outside it.

## The two maps

- **Jeff's** lives in the transcript: an *Activity → Step* table with one column per morning. Each cell picks a *version* of the step (leap up / get up / wake before the alarm). For the vacation morning, it built a numbered end-to-end walk with new cards placed under existing steps where they fit.
- **Dean's** is the [HTML page](dean-storymap/getting-ready-for-work-story-map.html) ([screenshot](dean-storymap/dean-map.png)): the backbone across the top, three outcome bands, each card above or below the line, added cards dashed, empty cells kept, and each band's assumptions listed under it.

Both treated the three mornings as **alternatives, not releases**. Jeff's coach first called its columns "release slices" and stacked them as bands. When the person asked, it said that was a mistake and drew a clear table separating outcome slices from release slices. Dean's coach offered "alternative outcomes" as its recommended option before slicing began.

## What Dean's library can learn from Jeff's plugin

1. **The body holds versions, not just tasks.** Jeff's first move: "You don't slice by choosing which steps to keep. You slice by choosing how well to do each step for a specific outcome." Good enough / better / best under each step. Our skills teach above-or-below-the-line and "tasks change shape," but they never name *versions of a step* as the thing you slice. That is a teaching gap.
2. **Thin, not short.** Every slice must run from beginning to end ("a car without brakes"). We protect the backbone, but we don't say this in a line people will remember.
3. **Fewer people make a smaller slice.** Narrowing who a slice is for is one of the quickest ways to shrink it. We don't teach that.
4. **Spend the best version where the outcome lives.** About a third of the luxurious cards stayed plain on purpose. That's a sharp lesson about not gold-plating.
5. **Slicing checks the map, and renames it.** When the vacation morning didn't fit, Jeff's coach first placed new cards under existing steps, then renamed the backbone to goal-level names ("Prepare to leave," "Leave home"). Ours added a new activity and offered renaming as a thought. Placing cards first, and fixing names that are too narrow, is the better habit.
6. **Name the time budget.** "This morning takes about 2½ hours. Where does that time come from?" connects slicing to capacity. That's a bridge our roadmap skill could use.

## What Jeff's plugin might find interesting in Dean's

Offered as curiosity, not critique:

1. **Empty columns as the visible cost.** "Rushing costs you exercise." Ours kept empty cells on the page and named each one as the trade-off.
2. **Assumptions written under each slice** ("Rests on: dog sitter arranged…"), so the deferred details show as assumptions rather than facts. Jeff's coach filled in specifics (an 11:30 flight, a kennel) and invited changes; ours labeled them.
3. **Ripples said out loud.** When the alarm decision changed an earlier conclusion, ours showed it before → after. Jeff's did this too for "Say goodbye," so this is shared ground.
4. **The core across slices.** Ours pointed out the tasks above the line in every morning (teeth, medication, clothes, keys) as the routine's true core, and the seed of a thinnest slice in software.
5. **A take-home even for practice.** Jeff's skipped the file because it was practice. Ours made the map anyway: a page to keep after the session.

## What neither did

- **Neither played What-About** (variations, exceptions) on its own, so "no hot water" and "working from home" never came up. Ours raised one (the dog); Jeff's offered a snow day as homework. Patton's book uses exactly these variations to fill the body.
- **Neither asked the person to do the slicing first.** Both proposed, and the person accepted. A human who pushes back would show more.

## Next

- Dean drives both live, to see what a person takes away
- Skill vs skill: Jeff's guide against `user-story-mapping` on its own
- Consider teaching "versions of a step," "thin, not short," and "fewer people, smaller slice" in `user-story-mapping-workshop` and `user-story-mapping`
