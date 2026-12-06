# Testbed

A place to put two ways of doing the same product framework side by side, and learn from the
differences. Run with the people who created the framework wherever we can.

**Nobody wins here.** When two packagings of a framework behave differently, the difference
(the **delta**) is a learning opportunity for everyone:

- for the people who built each entrant, including us: what the other one does that ours doesn't
- for the framework's own teaching: a lesson that's easy to miss, or a gap the material leaves
- for the PM reading the results: two points of view on the same craft, and why each makes sense

This repository aims to be as pedagogic as it is practical. The testbed applies that to our own
work: we put our skills next to the work of the people who invented these frameworks, to find
where we are strong, where we are weak, and what each of us can learn from the other.

## Collaborating with the people who created the framework

Each suite starts, where possible, as a collaboration with the framework's originator or a
recognized expert. The first we hope to run is with Jeff Patton, who created user story mapping.

- **They shape the canon.** Canon scenarios come from their published teaching, and we ask them
  to check that our answer keys say what they meant.
- **They see results first.** Nothing is published until the people whose work is in it have
  read it.
- **Their entrant is never copied here.** Each entrant file only says where to get it, under its
  own license.
- **Disagreement is welcome.** If an originator thinks a rubric criterion or a scenario is wrong,
  that conversation is itself one of the lessons, and it goes in the learning log.

## How it works

Each framework gets one folder (a **suite**). A suite holds three things:

- **Scenarios.** A handful of conversations to run, each with a simulated user. Keep it to about
  five so others can actually run it.
  - **Field** scenarios are everyday situations, written by whoever maintains the suite.
  - **Canon** scenarios come from the framework's original authors: an exercise from the book,
    a worked example from their article or class. Their answer keys are the authors' lessons.
    When a field result and a canon result disagree, trust the canon one: nobody taking the
    test wrote it.
- **A rubric**, with every criterion labeled by where its standard comes from (the framework's
  author, shared ground, or the user's experience), so readers can see whose yardstick is in use.
- **Entrants.** One small file per skill set under test: who made it, its license, where to get
  it, how to load it. The entrant's own files are never copied here.

After a run, a suite adds a **learning log** (`LEARNING.md`): one entry per delta, written as
lessons rather than scores. See [`_template/LEARNING.md`](_template/LEARNING.md).

## Ground rules

1. **Report the deltas, not a winner.** Scores by criterion and scenario, never one blended
   number, no rankings, no "versus" headlines. Every delta gets an entry in the suite's
   learning log: what it is, what each side can learn from it, and what it teaches a PM.
2. **Predictions first.** Write what you expect before any run, date it, and don't edit it after.
3. **Judge blind.** Strip anything that names an entrant before judging. Judge in pairs, in both
   orders.
4. **Say who wrote what.** Every scenario names its author. If an entrant's author wrote a
   scenario, say so in the results.
5. **Respect the entrant.** Follow its license. Switch off any usage counting it does. Share
   results with its author before publishing them.
6. **Cite public material only.** Books, articles, talks, public repos, by name and with links.
   Copy no book text beyond a short quote, and use no client material.

## Suites

| Suite | Framework | Scenarios | Entrants | Status |
|---|---|---|---|---|
| [user-story-mapping](user-story-mapping/README.md) | Jeff Patton's user story mapping | 3 field, 3 canon | 3 | Drafted, not yet run |

## Add a suite

Frameworks, canvases and templates are all welcome. Copy [`_template/`](_template/README.md) to a
new folder named for the framework, and follow its README. Better still, start by inviting the
framework's originator. You don't need to have built an entrant to add a suite, and you don't need a suite to
add your entrant to an existing one: open a pull request with one entrant file.

## Run a suite yourself

Clone this repo, then follow [`harness/README.md`](harness/README.md). You need any AI agent you
already use (Claude Code, Codex, Cursor and others), three fresh chat sessions and no API key.
Each suite folder has a `README.md` for people and a `CLAUDE.md` your agent can follow, so you
can also just open your agent in the suite's folder and ask it to walk you through a run.
