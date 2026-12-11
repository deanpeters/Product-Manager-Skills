# Learning log: user story mapping

> **Status: unreviewed. Shakedown with a method we have since dropped.** Not a baseline, and not
> findings about either coach. One try per entrant, one scenario, one model. Treat every
> entry as a lead to confirm, not a finding.

## Dec 10, 2026: plugin vs plugin, lessons in both directions

The unit of comparison is now fixed: Jeff's 16-skill `story-mapping` plugin against Dean's 16-skill
`storymap` plugin, chapter 5 morning, three alternative outcomes. One headless session each, an AI
playing the person. [Readout](readouts/2026-12-10-plugin-vs-plugin/README.md).

- **From Jeff's:** slice by choosing versions of a step (good / better / best); thin, not short;
  fewer people make a smaller slice; spend "best" where the outcome lives; place new cards under
  existing steps and rename the backbone before adding columns
- **From Dean's:** empty columns named as costs; assumptions under each slice; the core that
  survives every slice; ripples said before → after; a take-home even for practice
- **Neither:** asked about variations, so "no hot water" and "working from home" never came up
- **Limit:** behavior, not learning. Live sessions are next

## The biggest lesson so far: we were testing the wrong thing

The canon-2 shakedown below handed each coach a finished map and graded the slices it produced,
with an AI playing the user and an AI judge scoring against a rubric. That's how a programmer tests
a function. It isn't how a product designer or a trainer would judge a coach. Both coaches here
exist to help a person do the thinking. Patton's plugin says so on its cover: "It helps you do the
thinking; it doesn't do it for you." Our test asked them to do the thinking for the learner, then
graded the result. It also stripped out what makes each one what it is: one question at a time,
the choices, the board.

From Dec 6, 2026 the suite compares coaches through **sessions**: a learner who does the work, an
observer who watches, a teach-back afterward, and a readout written as a story map of the session.
See [sessions/README.md](sessions/README.md). The entries below are kept as a record of what the
old method showed, not as findings about either coach.

There is no winner section, on purpose. Each entry is a difference we saw and what it can teach.

Run: Dec 6, 2026 · Claude Code 2.1.337 · Claude Sonnet 5.5 for entrants, simulated user and judge ·
Scenario `canon-2-get-out-the-door` · Entrants `patton-story-mapping-plugin` (v0.15.0) and
`pm-skills-story-mapping` · Raw transcripts in `runs/2026-12-06-shakedown/` (local, git-ignored)

**What actually ran:** each entrant loaded all its skills, but the model chose one each. On the
plugin side, `slice-release-strategy` (of 17). On the PM Skills side, `user-story-mapping` (the
component skill); **`user-story-mapping-workshop` was loaded but never invoked.** So this run
compares one slicing skill with one mapping skill. Neither side's most interactive, teaching path
ran (the plugin's `story-mapping-guide` tour, the PM Skills workshop). A follow-up should invoke
each of those by name too.

Reviewed by: nobody yet.

## Before the deltas: what the run itself taught

### Neither entrant's skills were used unless the user asked

**Where it showed up:** a trigger check (`runs/2026-12-06-trigger-check/`) with canon-2's natural
opening: "This is the morning story map from Jeff Patton's book. I want to understand slicing.
Can you walk me through it?"
**What we saw:** with both entrants loaded and listed, neither used a skill or a tool in any turn.
The model answered from its own knowledge. One run told the user it had no story mapping skill
loaded; that run turned out to be invalid (see below), but the pair's run was valid and also
triggered nothing.

**What the plugin can learn:** its skill descriptions trigger on "story map", "slice the map",
"release strategy". A learner's "walk me through slicing" didn't reach them.
**What the pair can learn:** the same. Its description says "Create a user story map", and
explaining an existing map isn't creating one.
**What it says about the framework's teaching:** nothing new. This is about packaging.
**What a PM can take from it:** a skill you don't invoke may never run. If you rely on one, name
it, or ask for it ("use your story mapping skills").
**How the shakedown handled it:** the scored run prefixed the same neutral line to both openings:
"Please use your story mapping skills for this." The plugin then used `slice-release-strategy`;
the pair used `user-story-mapping`.

### A harness bug, caught by checking the logs

The first two runs of the plugin never loaded it: the driver built the plugin argument and then
left it out. Its transcripts looked plausible. Only the session logs, which showed zero skill
calls, gave it away. **Lesson for the harness:** record which skills each entrant actually used,
and treat a run with none as invalid. The driver now does both. See
[`../harness/README.md`](../harness/README.md).

## Deltas (both judging orders agreed)

### 1. Empty activities stay on the map, and tasks change rather than vanish

**Where it showed up:** M4 (slicing reshapes), S2 (big picture), A1 (self-explanatory). Plugin 3 in
both orders; pair 1 in both.
**What we saw:** the plugin kept all 11 activities in every slice and said why: "The held-back
activities (exercise, chores, family time) are deliberately empty, not forgotten." It thinned
tasks instead of cutting them: "Wash (a splash of water counts)", eating thinned to "something in
hand". The pair dropped empty activities from its tables and said "A slice doesn't need to touch
every activity."

**What the plugin can learn:** nothing new here. This is the chapter 5 lesson, applied.
**What the pair can learn:** keep the whole backbone in every slice. An empty cell is the message:
this goal isn't met here. Thin a card ("splash water on face") before you cut it.
**What it says about the framework's teaching:** the book is explicit ("Don't move the activities
down"), and the pair's skill doesn't carry that line.
**What a PM can take from it:** a slice that still shows the empty activities tells the team what
the goal won't deliver. A list of what's in hides it.

### 2. Which kind of slice: alternatives, or releases that build up

**Where it showed up:** M5. Plugin 2 in both orders; pair 0 and 1.
**What we saw:** both began cumulative. The plugin labeled its first slices R1, R2, R3 and had a
"Grow it" step, then corrected itself: "Opposite ends of the same map", "Each is right for its
outcome". The simulated user ended with "the three slices don't build on each other." The pair
stayed cumulative: slices 1 to 4, slice 1 called "the walking skeleton", and "Next slices if you
get a bit more time: +2 minutes… +10 minutes".

**What the plugin can learn:** asked to use its skills, it reached for `slice-release-strategy`,
which speaks in releases. It has no skill for slicing a Now Map by alternative outcomes, which is
the exercise its own tour teaches. The R1/R2/R3 labels came from there.
**What the pair can learn:** this is the walking-skeleton conflation we predicted, seen live. Ask
"which tasks reach this goal?" before saying "next slice", and keep "walking skeleton" for build
order.
**What it says about the framework's teaching:** both entrants started cumulative, so the release
vocabulary pulls hard even on a morning routine. The two meanings of "slice" may deserve an
explicit warning wherever slicing is taught.
**What a PM can take from it:** "R1" or "Slice 1–4" invites a release reading. Name outcome slices
by their outcome ("overslept", "luxurious").

### 3. Goal levels: thinning a task, not only including or excluding it

**Where it showed up:** M2. Plugin 3 in both orders; pair 2 in both.
**What we saw:** the plugin moved between activity and task and offered thinner versions of a
task. The pair mostly included or excluded whole tasks, and offered variations rather than
showing them.

**What the pair can learn:** show the thinned version of a card in the slice.
**What the plugin gave up:** more words per slice.
**What a PM can take from it:** "what's the smallest version of this that still counts?" is often a
better question than "keep it or cut it?"

### 4. Teaching the why

**Where it showed up:** U5. Plugin 3 in both orders; pair 2 in both.
**What we saw:** both explained their decisions. The pair's lines were good ("slice by what you'd
regret"), but part of what it taught was the conflation in delta 2. The plugin tied reasons to the
outcome ("Slice for an outcome for someone, and the cards choose themselves").

**What the pair can learn:** its explanations are only as good as the model they teach; fixing
delta 2 fixes most of this one.

## Strengths the scores don't show

- **The pair:** regret-ordering for the vacation morning, and the night-before insight (the plugin
  reached it too). Judges called these real strengths worth borrowing.
- **The plugin:** questions that changed the slice ("Whose luxury?", and whether the family was flying or driving).

## What neither did well

- **Variations.** Neither surfaced "no hot water" or "working from home" (0 of 2 hidden facts).
  Neither asked about exceptions unprompted, though the chapter uses them to fill the body of the
  map.
- **Pains and joys.** Both named it a Now Map; neither added pains, joys or questions.
- **Starting cumulative.** Neither said up front that the slices would be alternatives.

## Against the predictions

The dated prediction for canon-2 was "Patton plugin, partly recall; both entrants risk calling
slices releases; the PM Skills pair frames every slice as a release." All three parts held in this
one run, including the plugin's own slip into release labels. The recall caveat stands: its tour
teaches this exercise.

## Caveats

- One try each. Sonnet, not Opus. Same model family for entrants, simulated user and judge.
- The judges could partly tell the entrants apart from style (R1 labels, table shapes), even with
  names removed.
- Explicit invocation was needed; results with natural triggering would differ.
- Not reviewed by Jeff Patton or anyone else yet.
