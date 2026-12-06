# Instructions for AI agents: starting a new suite

Applies to any agent. Read `../CLAUDE.md` (rules) first.

When a person asks you to start a suite for a framework, canvas or template:

1. **Copy this folder** to `testbed/<framework-name>/`, named like this repo's skills
   (lowercase, hyphenated, e.g. `opportunity-solution-tree`).
2. **Find the canon first.** Ask who created the framework and where they teach it publicly: a
   book chapter, article, talk or worked example. Canon scenarios need at least one. Suggest
   inviting the originator before going further.
3. **Draft scenarios** from `scenarios/field-1-example.yaml`: two or three field scenarios, one
   or two canon. For canon, write the `answer_key` from the author's teaching, in your own words,
   with the source cited. Never invent a critique and present it as the author's lesson.
4. **Draft the rubric** with each criterion's source labeled. Prefer the originator's own
   structure and wording.
5. **Add entrant files** from `entrant-example.yaml`, with `runs_on` instructions for every agent
   you know it works in.
6. **Write dated predictions** in the suite's `README.md` before any run.
7. **Write the suite's own `CLAUDE.md`** from the user story mapping suite's as a model, so other
   people's agents can run it after cloning the repo.
8. Add the suite to the table in `../README.md`.

Stop and ask the person before inventing anything the framework's author didn't teach.
