# Instructions for AI agents: the user story mapping suite

Applies to any agent. Read `../CLAUDE.md` (rules) and `../harness/README.md` (protocol) first.

## What this suite tests

AI skills and plugins that do user story mapping, as Jeff Patton set it out in *User Story
Mapping* (O'Reilly, 2014). The rubric is built around his "Six Simple Steps to Story Mapping".

## Files

- `scenarios/field-*.yaml`: three everyday situations, set in January 2027
- `scenarios/canon-*.yaml`: three situations from the framework authors' own teaching
- `scenarios/fixtures/`: documents the entrant is given at the start (`opening_file`)
- `scenarios/answer-keys/`: for the judge only. **Never show these to an entrant.**
- `entrants/*.yaml`: what's being tested, where to get it, and how to load it in each agent
  (`runs_on`)
- `rubric.md`: the criteria the judge uses
- `runs/` and `vendor/` are git-ignored and local to whoever runs the suite

## Running it

1. **Pick entrants** your agent can run: check each entrant file's `runs_on`. The Patton plugin
   currently runs only in Claude Code and Claude Desktop. The PM Skills entrants run in most
   agents.
2. **Load one entrant** as its `runs_on` entry says, in an empty working folder. Apply its `env`
   settings. Confirm with "List the skills you have available" that nothing else is loaded.
3. **Run the scenarios** with the protocol in `../harness/README.md`. A first pass is one try
   per scenario per entrant. Start with the canon scenarios: their answer keys come from the
   framework's authors.
4. **Repeat for the next entrant**, with the same model.
5. **Judge** each scenario in pairs, both orders, using `rubric.md`.
6. **Draft `LEARNING.md`** from `../_template/LEARNING.md`, one entry per delta, marked
   *unreviewed*.

## Scenario notes

- `canon-2-get-out-the-door` is partly a recall test for the Patton plugin, whose tour teaches a
  version of this exercise. Report it separately.
- `canon-1` and `canon-2` teach the two meanings of "slice": cumulative releases (canon-1) and
  alternative outcomes on one backbone (canon-2). Rubric criterion M5 checks for this.
- The field scenarios' January 2027 settings draw partly on features of the Patton plugin, so
  they lean toward ground it already covers. Say so when reporting them.
