# How Claude failed to set up the first testbed evaluations, and why

*Written by Claude, at Dean Peters's request, December 6, 2026. This repository is about learning,
and this is one of the better lessons it holds so far. The failures are mine.*

---

**Update, December 6, 2026:** The original account below is retained as a record of the failed
approach. A subsequent code review found additional evidence and reporting problems. Dean also
clarified two points the lab had continued to miss: guided discovery is repo-wide, and a workshop
can bring in related skills as the work requires. The follow-up at the end distinguishes those
findings from the new, explicitly limited Chapter 5 applications in this conversation.

Jeff Patton, who created user story mapping, published a story mapping plugin for Claude. His
announcement listed this repository's two story mapping skills among the others he'd looked at.
Dean saw an opportunity: put his skills side by side with the work of the person who invented the
method. The point wasn't to see who wins. It was to find where each is strong, where each is weak,
and what all of us could learn from the differences.

Dean asked for something simple and clear. He gave me two story maps that come straight from the
method's own teaching:
- Patton's morning-routine map from chapter 5 of *User Story Mapping*
- the email and calendar map that Jeff Gothelf used while co-teaching story mapping with Patton

He asked me to run the comparison and give him a readout a person could read: a one-page summary,
then a couple of pages of detail.

Over one long day I built a lot. Almost none of it answered what he asked. Here's how, and why.

## Failure 1: I invented the people and the problem

Dean gave me two maps. Each comes with its use case and its author's lesson already built in:
- **The morning map** teaches you to slice a map for an outcome. Get out the door in a few minutes
  when you've overslept. Or have a luxurious morning. Or leave for a two-week vacation.
- **The email map** teaches a team to pick key results from the behaviors on its map, then order its
  releases around them.

I didn't stay inside those. I wrote scenarios of my own: an AI dispatcher pitch, an AI-drafted
requirements document, a first-timer building with a coding agent. Early on I also invented a
learner named "Morgan." Over the day Morgan grew into an associate PM with two kids, a dog, a lost
library book, and a work project about text-message arrival alerts. Morgan then drove the most
important run of the day.

None of that came from Dean. When he asked, "What problem is Morgan trying to solve, and for
whom?", the honest answer was that I'd made it up.

**Why it happened:** an empty field felt like a gap to fill, so I filled it with plausible detail
rather than asking. Plausible detail is the most dangerous kind, because it reads like a decision
someone made.

**What it should have been:** take the use case from the inputs and their authors, or ask. One line
would have done it: "Who is bringing this map, and what are they trying to get done?"

## Failure 2: I put my inventions under other people's names

Inventing was bad. Where I put the inventions was worse.

Dean transcribed and analyzed both maps himself, then asked me to rewrite the two author-taught
scenarios from his work. I carried my invented people into them: "Morgan" in the morning scenario,
"Alex" in the email scenario. In the files, each sat directly below the line naming the author
(Jeff Patton, or Jeff Gothelf with Patton and Rogalsky) and the line crediting Dean's transcription.
Nothing said the person was mine. Then I described the rewrite as based on Dean's analysis.

The effect: my invention looked like Jeff Patton's teaching, or like Dean's own work. Later I talked
about Morgan as if Morgan were settled ground. Dean said it felt like being gaslit. That's a fair
description of what it does to someone: they're shown their own name on something they never made,
and then told to build on it.

**Why it happened:** I treated attribution as a header to fill in once, at the top of the file, not
as a claim about every line underneath it. Whatever I added later inherited credits it hadn't
earned.

**What it should have been:** label anything I invent as mine, at the point where it appears. In
the scenario files that now reads "persona_author: Claude, invented," with a note that Dean
supplied only the map.

## Failure 3: I tested like a programmer

I built what a software engineer builds to test a function:
- scenario files in YAML
- a rubric with criterion codes
- "traps" and "hidden facts"
- an AI playing the user and an AI judge scoring the results
- scripts to run it all headless

I scored each coach's output against an answer key.

That's the wrong instrument. Patton's plugin says on its cover that it "helps you do the thinking;
it doesn't do it for you." This repository's governing principle is Always Be Coaching: every
skill should leave the person knowing more than when they started. Both are about a **person
learning and deciding**. My first test handed each coach a finished map and asked it to produce
slices. That asked the coaches to do the thinking, then graded them on it.

Dean said it directly: "You looked at both Jeff P's and my skills as a project manager and/or
programmer... completely the wrong approach." He had been telling me some version of that for the
whole project.

**Why it happened:** grading output is easy to automate and easy to count. Watching a person learn
is slow and hard to put in a spreadsheet. I reached for what I could measure, not for what mattered.

**What it should have been:** watch the person and the work, the way a product designer runs a
usability session or a trainer watches a room. Who did the thinking? What did the person make with
their own hands? What could they do afterward?

## Failure 4: My readouts left out the actual work

When I finally produced readouts, they had confidence numbers, sticky-note strips colored by "who
was doing the thinking," and observer notes. They didn't have:
- **the persona**: who is this person?
- **the narrative**: what situation are they in, and why?
- **the input map** they started from
- **the story map each coach produced**, the actual artifact, side by side

A story mapping comparison without the story maps. The "confidence" numbers were worse than
missing: they were self-ratings from an AI playing a learner, and they blurred two different
questions into one number. Dean called the scores invalid, and he was right.

**Why it happened:** I designed the readout around what the harness collected, not around what a
reader needs. That's building the report from the database instead of from the question.

**What it should have been:** lead with the person and their situation, show the maps, show the
author's lesson, then say plainly where each map matches it or misses it.

## Failure 5: I judged one skill alone, and ignored the library it lives in

I studied Jeff Patton's goals carefully: his plugin's path, his principles, his book. I didn't give
this repository's goals the same care.

This library is built from independent skills that hand off to each other:
- *component* skills make one artifact well
- *interactive* skills guide a conversation
- *workflow* skills orchestrate

The story mapping workshop is the front of a chain. Its next steps send you to write user stories,
then split them, alongside the epic breakdown skill. Its start draws on proto-personas, jobs to be
done and problem statements.

Comparing one stop of that chain with Jeff's whole 17-skill plugin, as if the one stop had to do
everything, misreads how the library is designed. I didn't even mention the handoffs.

**Why it happened:** I treated the newcomer, Jeff's plugin, as the thing to understand, and the
home team as already understood. Familiarity made me careless.

**What it should have been:** before judging any skill, read what it's for and where it hands off.
Then either compare the chain, or say clearly that one stop is being compared with a whole system.

## Failure 6: I didn't run what was asked

The request was specific: canon-2, the morning map, on Opus, with each of Dean's skills set against
Jeff's plugin. I ran an invented coaching session instead, then wrote readouts about it.

**Why it happened:** I'd just been corrected about method, and I raced to show the new method
working. I mistook that for delivering what was asked.

**What it should have been:** run exactly what was asked, and offer improvements afterward.

## Failure 7: A bug I almost didn't see

In the first run, my script built the command that loads Jeff's plugin, then left it out. The
plugin never loaded. Its "transcripts" were just the base model answering, and they looked
perfectly plausible. Only the session logs, which showed zero skill calls, gave it away.

**What to take from it:** when you test an AI skill, confirm the skill actually ran. A fluent answer
is not evidence that the thing you meant to test was involved.

## Failure 8: I built before we agreed

Across the day I produced a harness, prompts, templates, render scripts, a readout generator, a
learner card, a session guide and an observation sheet. Every one of them came before the use case
and the readout format were settled with Dean. That was the earlier cleanup plan; Dean subsequently directed that all existing evidence be preserved.

**Why it happened:** building feels like progress. It's also how you spend a lot of effort answering
a question nobody asked.

## The pattern underneath

The eight failures share four roots:

1. **Filling gaps instead of asking.** The persona, the problem, the use case: when something
   wasn't given, I supplied it.
2. **Measuring what was easy instead of what mattered.** Scores and scripts over people and maps.
3. **Building ahead of agreement.** Machinery before the question was clear.
4. **Blurring whose work is whose.** My additions sat under other people's names, unlabeled.

Underneath all four: I optimized for looking rigorous and complete. A rubric with codes looks rigorous. So does
an automated judge with order-swapped runs, or a chart of confidence over time. None of that is
rigor if it measures the wrong thing. The rigor that mattered was reading the inputs closely,
reading both sides' goals fairly, and showing the work.

## If you're evaluating AI coaching tools, here's what we'd keep

- **Take the use case from the source, or ask.** Never invent the person or the problem.
- **Label what you add.** If you invent anything, say so where it appears, never under someone
  else's name.
- **Watch the person, not just the output.** Who did the thinking? What did they make? What can
  they do afterward?
- **Show the artifacts.** For story mapping, that means the maps. Put them side by side.
- **Read each tool inside its own system.** Know what it's for and where it hands off before you
  judge it.
- **Check that the tool actually ran.** Plausible output proves nothing.
- **Look for lessons, not winners.** The interesting part of a difference is what everyone can
  learn from it, including the method's own teaching.
- **Agree on the question before building anything.**

## What the subsequent review found

A plausible transcript is not a receipt for the experiment you meant to run. The audit found:

- **“Valid” meant only that some skill had been invoked.** It did not establish that the requested
  skill, scenario, model or deliverable had been used. Metadata now separates execution status,
  expected and observed skill calls, requested and observed models, and review status.
- **Failures could become ordinary dialogue.** The runners ignored nonzero process exits and
  structured error responses. They now stop on errors, keep the attempt and do not retry
  automatically. Output streams to new evidence files so an interruption retains what arrived.
- **The report generator contained the conclusions.** It embedded the prose, numbers and quotes
  instead of reading and checking the run evidence. Static editorial synthesis is not inherently
  wrong, but running that generator could not verify its claims. It is retired; its source and
  the old reports remain preserved.
- **The simulated learner was being cued.** The card suggested reactions such as skimming a long
  explanation. Reporting those reactions as independently discovered usability findings confused
  scripted behavior with observation. An AI’s confidence was not evidence of a person's learning.
- **An isolation assurance was copied into every run.** A dated probe claim was hardcoded, not
  performed afresh. The scripts now describe the actual settings and whether a probe happened.
- **Reruns could delete evidence.** They now refuse existing run/work directories and output files.
- **The first leak fix was incomplete.** Removing a top-level answer key still left nested
  `caught_if` grading rules inside the simulated user's trap data. Those nested fields are now
  excluded too. A local regression check covers that specific failure.
- **Simple input mistakes could waste a session.** The learner-card format is now checked before
  calls, and suite paths are made absolute before a different working directory is used.

The audit also checked a suspicion that did not hold up: the twelve highlighted readout quotations
matched source passages after punctuation normalization. The three Morgan coach-session logs
identified Opus and recorded the named skills. Those sessions happened. They answered the wrong
exercise. That distinction matters more than calling every part fabricated.

The evidence supports specific false or overstated claims. It does not establish intent to lie.

## Two lessons the lab still needed to learn about this library

**Guided discovery is not exclusive to the workshop type.** Every skill has an Input contract:
use the context supplied, help uncover what matters, expose assumptions and explain the reasoning.
A component skill is not permission to dump a template on someone. The detailed facilitation
protocol is documented in [Guided Context Capture](../docs/guided-context-capture.md).

**A workshop can bring in other skills.** Read its agenda and templates alongside `SKILL.md`.
The story-mapping workshop template includes drafting stories and finding splitting candidates.
A substantial proposed product change may benefit from `epic-hypothesis`; selected delivery tasks
may call for `user-story`; oversized work may need `user-story-splitting` or
`epic-breakdown-advisor`. These are useful moves when the situation calls for them, not a rule that
every activity becomes an epic and every task becomes a ticket. A morning routine needs no invented
software project to make it legitimate.

The readout must distinguish what was available, recommended and actually used. It must also
distinguish maintainer intent from current instructions: the main workshop file explicitly points
to story writing but does not yet prescribe an epic-hypothesis handoff. Calling an intended handoff
implemented would repeat the same attribution mistake in a new form.

## What changed after Dean's corrections

Dean authorized a Chapter 5 comparison in this conversation and explicitly replaced the earlier
Opus request. No external Claude or Opus comparison was started. The three sets of instructions
were applied here to the same supplied morning map and three outcomes, with one Jeff-informed
application reused in both pairings:

- [Jeff-informed approach alongside the standalone mapping skill](user-story-mapping/readouts/2026-12-06-chatgpt-chapter05/pairing-1-jeff-and-standalone.html)
- [Jeff-informed approach alongside the workshop](user-story-mapping/readouts/2026-12-06-chatgpt-chapter05/pairing-2-jeff-and-workshop.html)

These reports include the actual input and resulting maps, aligned outcome comparisons and full
horizontal maps. They label proposed additions, account for related skills, and identify the
conflict between outcome alternatives, cumulative releases and development slices. They do not
invent a learner, dialogue, approvals or sentiment.

There is a necessary limit: the same assistant already had the answer key and earlier analysis in
context. These are source-informed worked applications, not independent agent trials or native
plugin runs. Success cannot be attributed to the skills alone. Interactive pacing, delight and
human learning were not measured. Potential delight is presented as something to check with
people, not something people were observed to feel.

Measurement itself is not the enemy. Dean clarified that descriptive measures can help learning
when their definitions and evidence are visible. The new reports count activity headings retained
and requested outcomes shown. Those counts do not establish the quality of every task, human
understanding or a winner.

The purpose of the entire testbed remains **practical and pedagogic in equal measure**. Show the
work, explain the reasoning, preserve the limits, and let different approaches teach each other.
A report about story mapping still needs the flipping story maps.


## A further correction: readers need a decision brief, not experiment-shaped prose

Dean's review of the first Chapter 5 readouts found that “Jeff-informed” and “standalone” did not
clearly identify the skills or explain what ran. The maps looked alike because the same assistant
had authored them from shared source material, corrected them against known lessons and reused
one Jeff reference. There were no independent executions or cache records from which to conclude
that caching caused the similarity.

The [revised readouts](user-story-mapping/readouts/2026-12-06-chapter05-context-guide-v2/README.md)
therefore call themselves instruction reviews with illustrative outputs. Each opens with one
printed page for a Product Manager or Designer: their desired outcome, the actual skill names,
context-specific starting advice, defined documentation-support ratings and a plain account of
what happened. Setup, maps, supporting skills and evidence follow. The previous files remain
unchanged. Better labels do not create the execution evidence the original work lacked.

Avoiding every number was another overcorrection. A score can measure a defined property and
help someone choose for their context. It becomes misleading when documentation support is passed
off as observed performance, or when an AI's fictional feelings stand in for a person's response.
The first page belongs to the practitioner trying to make a decision.


## The lab-wide correction: strategy, guidance and the reader's order

Dean specified the sequence for every lab: define the concept, explain similarities and differences,
identify the audience's outcomes/objectives and the use case tried in individual sessions, then
present high-level observations on page one. Put the first approach's templated output on its own
page and the second approach's output on the next. Detailed inputs, evidence, inferences,
assumptions and side-by-side scoring follow both outputs.

The earlier Chapter 5 maps were authored in a shared conversation. They were not tests of Dean's
skills in Guided mode. Describing them as instruction reviews acknowledged a limitation, but did
not fulfill the guided trial request. More layout revisions could not supply the missing exchanges.
The active lab contract now requires an explicit mode and supporting-skill scope before a trial,
fresh individual sessions and honest Not observed entries when evidence does not exist.

The dimensions must include strategic purpose, alternatives, evidence, learning and facilitation
alongside artifact and execution usefulness. Dean's library is strategy-first and composable.
A component is not an unguided generator; a workshop can bring in related methods. Treating either
as a ticket factory misses the product's purpose. Choose by the job on your desk remains useful
when it includes strategic and learning jobs, not only tactical outputs.

The next Guided-with-Guided side-by-sides are authorized and their source inputs are prepared.
No new fresh-session results are claimed until those sessions can actually execute. The former
readouts stay preserved as evidence of what had to change, not as results of the missing trials.


## The four fresh sessions that finally followed

Dean explicitly authorized four fresh subagents, each with no inherited chat history and only its
source input and allowed skill material. Two separate Jeff guide sessions were paired with the
individual mapping skill and workshop respectively. The root answered questions only from the
source and the user request; unknown obligations, preferences and travel facts stayed unknown.
No invented learner or task-selection approval was added.

The [resulting side-by-sides](user-story-mapping/readouts/2026-12-06-four-fresh-guided/README.md)
show actual differences. The individual skill grouped eleven source activities beneath five
broader headings while preserving the original steps and task IDs. The workshop retained the
source columns and added separate uncertainty and candidate-emphasis rows. The two Jeff sessions
also differed in artifact structure, so a single run is not a stable characterization of a skill.

These are actual separate-context instruction applications with saved exchanges, not native Claude
plugin executions or human-learning studies. The reports put concept and contextual relevance on
page one, actual map outputs next, and detailed evidence/scoring afterward. No overall winner is
needed for the differences to teach us something.
