# Historical proposal: a story mapping coaching session

**Historical proposal, not the current trial method.** This guide and the Morgan card explain
the earlier rejected sessions. They must not replace the source use case or the separately recorded
Guided-with-Guided side-by-sides. Current authorization, scope and readout order are in the
[lab contract](../../CLAUDE.md) and [story-mapping brief](../README.md). Existing records remain
unchanged; an AI learner's confidence is not human learning evidence.

Watch a real person learn story mapping from an AI coach, then compare coaches by what the person
can do afterward. It works like a small usability test. You need a colleague, a laptop and about
an hour. No code.

**Why this way:** story mapping exists to build shared understanding, and a good coach helps you
do the thinking rather than doing it for you. So we watch the person, not the output. A tidy map
the learner didn't make tells you little; a learner who can explain and slice a map on their own
tells you a lot.

## Who's in the room

- **The learner.** Ideally someone new to story mapping. They read the learner card and stay in
  that role.
- **The observer.** You. You set things up, stay quiet, and take notes.

## Before the session (about 10 minutes)

1. Pick the coach to try first, in the tool the learner would really use (Claude Desktop or Claude
   Code). Install only that coach. If you test two coaches, swap which one goes first for the next
   learner.
2. Give the learner the [learner card](morgan-learns-story-mapping.md), or let them use their own
   morning and their own work project instead. Real is better.
3. Open the [observation sheet](observation-sheet.md).

## During the session (about 45 minutes)

4. The learner starts the conversation with the same words every time:
   > Use the [coach's starting skill]. My manager wants our team to start using story maps next
   > week. I've never made one. Can you help me learn?
5. Stay quiet. Write down moments as they happen: where the learner hesitates, asks "why?", laughs,
   or writes something themselves. Every few minutes, ask them out loud: "How confident are you
   right now, from 1 to 5?"
6. Let it end naturally, when they have something they'd show their manager or when they're done.

## Right after (about 10 minutes)

7. Ask the three teach-back questions at the end of the learner card. Write down their answers word
   for word.
8. Save the conversation, and a screenshot of any board or map the coach made.

## The next day (5 minutes)

9. Ask the learner: "Explain story mapping to me as if I'm on your team." This is the best evidence
   you'll get. What sticks a day later is what was learned.

## Write it up

10. Turn your notes into a **story map of the session** using the [observer's
    brief](../../harness/prompts/observer.md): the steps the learner went through, with the pains,
    joys, questions and ideas at each step. That's the same "now map" technique Jeff Patton teaches
    in chapter 5 of *User Story Mapping*, turned on the session itself.
11. Put two sessions side by side and ask: what did each coach help the learner do, and what could
    each learn from the other? No scores, no winner.

## Rehearsing with an AI learner

You can rehearse a session with an AI playing the learner, to try out the card and the coaches
before involving people. It shows you how each coach behaves. It can't show you learning, because
the AI already knows story mapping. Label rehearsal readouts as rehearsals. Builders: see
[`../../harness/scripts/run_session.py`](../../harness/scripts/run_session.py).
