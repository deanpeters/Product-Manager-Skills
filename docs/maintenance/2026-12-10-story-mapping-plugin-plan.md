# Plan: the `storymap` plugin, a workshop-led chain of skills

**Date:** Dec 10, 2026 · **Status:** Done. Phases A0-C shipped in v0.87 (Dec 10) as the `storymap` plugin, 16 skills. Phase D ran headless the same day ([readout](../../testbed/user-story-mapping/readouts/2026-12-10-plugin-vs-plugin/README.md)); live sessions and skill vs skill are still to come. Phase E: `10DEC26.md` · **Builder doc**
**Why this exists:** `HANDOFF.md` (Dec 7 addendum). Claude and Codex each put one of this library's
skills next to Jeff Patton's whole 17-skill plugin. That compared a single skill with a whole
package. Before another side-by-side, the library needs a package-sized entrant of its own.

## 1. The shape: a workshop that walks a chain

The plugin is not a bag of skills. It is **one workshop that walks a person through the activity of
story mapping and, at each stop, offers the neighbor skill that does that stop's job best.**

- **The spine:** `user-story-mapping-workshop`, run with `workshop-facilitation`
- **The stops:** independent skills the workshop *recommends* when the session needs them. The
  person can take one, skip it, or bring what they already have. No stop is required, no stop
  depends on another, and no handoff schema is involved. This is the "route, not a pipeline"
  convention from `eol-process`
- **Solo path:** `user-story-mapping` for someone who wants the map without the facilitation

We do not match Jeff's plugin skill for skill. We support the same activity and its outcomes with
the smallest set that does the job.

## 2. The chain: design thinking and systems thinking (13 skills + 1 to build)

The chain follows how a product manager thinks, not how a team ships. Design thinking supplies the
order (frame, empathize, open up opportunities, choose deliberately). Systems thinking is what the
map itself does: it shows the whole activity, how its parts depend on each other, and what
changes ripple through when one part changes.

| Stop | The person's question | Skill(s) | Offered when |
|---|---|---|---|
| 1. Frame | What problem, for whom, and why does it matter? | `problem-statement` | No clear problem or "why" in what they brought |
| 2. Empathize | Who are they, and what are they trying to get done? | `proto-persona`, `jobs-to-be-done` | Users are vague, or the "why" behind their actions is missing |
| 3. Open up | Which opportunities, and have we looked past the first idea? | `opportunity-solution-tree` | A Later Map is anchored on a single solution |
| 4. Position | Does each opportunity matter, and is it truly ours? | **`competitive-matrix` (new)** → `positioning-statement` | Before an opportunity earns a map |
| 5. Map the system | What happens, in story order, and what depends on what? | **workshop** (spine), `user-story-mapping` (solo), `workshop-facilitation` | Always: this is the core |
| 6. Envision | Can we tell it as one person's story? | `storyboard` | The team needs shared understanding beyond the map |
| 7. Slice for outcomes and learning | Which outcome first, and what must be true? | `assumption-mapping`, `epic-hypothesis` | A slice rests on beliefs nobody has tested |
| Tail | (Software Later Maps only) Which story first, and how small can it get while still delivering value? | `user-story`, `user-story-splitting` | Offered at the end; never for a Now Map of everyday life |

**Stop 4 is the strategic heart.** Two steps, modeled on Dean's competitive-matrix canvas:

1. **Competitive matrix (new skill, `competitive-matrix`).** List four or five alternatives: anything
   the persona could use to get the job done instead of you. A good matrix mixes these kinds:
   - **Competitors:** direct (same category) or indirect (a different product for the same job)
   - **Keep what they have:** stay with the current tool or vendor, upgrade it, or do nothing.
     Switching has a cost, so "no change" is always on the list
   - **Do it manually:** by hand, by phone, on paper, by email, with a clipboard
   - **Hire somebody:** an employee, a contractor, an agency, a consultant, or an outsourcer
   - **Homegrown:** the spreadsheet Mikey wrote in 2015 with a macro, the shared inbox, the
     Access database nobody dares touch, "we just call Sarah"
   - **Roll their own with AI:** a prompt someone reuses, a custom GPT or project, an internal
     agent, an app vibe-coded over a weekend. Today's Mikey's spreadsheet: nearly free to start, so
     it's increasingly the first thing a persona tries. Place it honestly: it often scores well on
     speed and fit. Its weak spots usually show up later (who maintains it, can it be trusted with
     the data, does it still work when its builder leaves)
   The non-competitor alternatives are often the hardest to beat: they're familiar, they fit the
   exact process, someone is proud of them, and choosing them means nobody has to buy anything new.
   A matrix of competitors only is the classic miss: it positions you against companies while the
   persona is actually comparing you with Mikey's spreadsheet.

   Then place every alternative **and your own product** on two fixed axes (Dean's decision, Dec 10):
   **x = benefit** (how much what it delivers matters to the persona, Low to High) and **y =
   differentiation** (how different it is from the other alternatives in a way the persona values,
   Low to High). High benefit, low differentiation is table stakes. High differentiation, low
   benefit is a gimmick. Top-right is the position worth taking. Each placement carries a one-line
   reason. The canvas's own test still applies: *be real: is your product really top-right?* A team
   that places itself there with no reason a persona would recognize hasn't found its position yet.
2. **Positioning statement (`positioning-statement`, exists).** A value proposition (one key
   benefit the persona would care about, never a feature list) and a statement of differentiation
   against **the alternative the persona most often compares you with**, taken from the matrix.
   Checks: relevant to the customer's need, credible for the brand, differentiated and appealing.

Benefits come from earlier stops (the persona's gains in `jobs-to-be-done`, the outcome in
`opportunity-solution-tree`), so the matrix is grounded in the person, not the feature list.

**`user-story-splitting` is a differentiator, not delivery plumbing.** Splitting is thinking:
every split pattern asks what value a smaller slice still delivers, so a story stays a promise of
an outcome instead of a fragment of work. It keeps the map's "who and why" alive all the way down.
It replaces `epic-breakdown-advisor` here, which covers the same patterns.

**Out of scope by design, not gaps:** prototyping a release, sending to delivery, release metrics,
launch, whiteboard pushes. Those are shipping mechanics, and this plugin is about the thinking that
decides what is worth shipping. `epic-breakdown-advisor`, `pol-probe-advisor`
and `launch-metrics` stay in the library, outside this plugin.

## 3. Work, in order

### Phase A0: build `competitive-matrix` (new Component skill, needs Dean's OK)
Canvas as the template, with fixed axes x = benefit and y = differentiation: four or five
alternatives (competitors, keeping what they have, doing it manually, hiring somebody, homegrown
tools, rolling their own with AI) plus your product; placement with a one-line reason each; the
"be real" check; hand the nearest
alternative to `positioning-statement`. `template.md` + two-domain examples (Fieldlight SaaS,
Northfield industrial). Provenance: cite the practice (competitive matrix, Moore positioning), not
the source canvas.

### Phase A: make the workshop a chain spine (skill edits, needs Dean's OK)
1. Add a "Stops along the way" section to `user-story-mapping-workshop`: each stop, its trigger,
   and its numbered option. Recommend, never auto-run. Inline anything a stop needs so the workshop
   still runs standalone
2. Add a **systems view** to the map: what depends on what, and when a change at one stop ripples
   into another (a new user, a dropped opportunity, a changed outcome), say so and show before → after
3. Add **Now Map vs Later Map** to Key Concepts (chapter 5: map how it works today first)
4. Rework Q5 into **Now / Next / Later**: two slice lines across the map, three slices (Dean's
   decision, Dec 10). Each slice is named for the outcome it achieves, not "Release 1/2/3" or
   "MVP." The **walking skeleton** comes out of Q5 entirely: it becomes an optional build step,
   offered only for software and only after Now is chosen, next to `user-story-splitting` (as
   Patton separates `slice-release-strategy` from `plan-development-strategy`). Open: how to
   handle Patton's *alternative* morning slices, which aren't a sequence
5. Add the **non-software guardrail**: a Now Map of an everyday activity ends at a sliced map and
   its lessons, with no epics, no stories, and no splitting
6. Bring `user-story-mapping` (solo) in line on items 2-5, with a lighter touch
7. Keep ABC: each change carries its "why," an anti-pattern, and an example. Update `template.md`
   and both domain examples where the slice structure changes

### Phase B: package it (smallest extension of what exists)
1. `pm-skills.config.yaml`: add an `activity_plugins:` key listing `story-mapping` with its
   members and entry point. The skills keep their one home in a lifecycle bundle
2. `scripts/build-plugins.py`: generate `plugins/storymap/` and its `marketplace.json`
   entry from that key; include only the Core skills a plugin lists (here, `workshop-facilitation`)
3. `scripts/check-bundles.py`: validate that activity plugins name real skills, without applying
   the one-home rule to them
4. Run the drift loop: `build-plugins.py` → `generate-catalog.py` → `build-dist.sh` →
   `validate-skills.sh` → `check-dist-freshness.py` → `check-library-drift.py`
5. No ZIP for Claude Desktop in this pass

### Phase C: check that it works (plumbing only, not evaluation)
1. Real install: `/plugin install storymap@pm-skills` in a clean Claude Code session on
   the subscription login (never an API key)
2. Probe: list the skills it loaded; confirm only the plugin's members and the built-ins
3. Dry run on the morning backbone: does the workshop start, offer stops sensibly, and stay away
   from stories?

### Phase D: the two side-by-sides (Claude Code, subscription login)
1. **Plugin vs plugin:** Jeff's plugin (front door `story-mapping-guide`) and `storymap`
   (front door the workshop), both installed natively, on chapter 5 "getting ready for the day."
   Record versions, membership, entry point, mode, and which stops each actually used
2. **Skill vs skill:** pairs that do the same thinking job (e.g. `frame-the-story` and
   `problem-statement`; `understand-users` and `proto-persona`; `explore-possible-solutions` and
   `opportunity-solution-tree`; `build-the-backbone` + `expand-the-map` and `user-story-mapping`;
   `slice-release-strategy` and the workshop's slicing; `test-risky-assumptions` and
   `assumption-mapping`; `plan-development-strategy` and `user-story-splitting`, both of which
   break cards into smaller buildable parts). Name any dependencies
   on both sides; say so where no counterpart exists
3. Inputs: the source-backed fixture `testbed/user-story-mapping/scenarios/fixtures/morning-routine-backbone.md`.
   No invented personas. Keep source facts, operator answers, proposals and unknowns apart
4. Readouts in the agreed order: concept and difference; who it's for and the use case;
   observations; **each actual story map on its own pages**; then evidence and assumptions. Lessons
   from the deltas for both sides. No overall winner

### Phase E: record it
`testbed/user-story-mapping/LEARNING.md`, a dated handoff brief, the CLAUDE.md status block.
Commit only when Dean says so.

## 4. Decisions for Dean
3. **Persistent map file:** the person's own markdown map that any stop can read and none requires,
   or keep the no-schema rule and name it as a difference from Jeff's plugin?
Decided Dec 10: axes x = benefit, y = differentiation; plugin name `storymap` (namespace `/storymap:<skill>`; renamed from `pm-story-mapping` Dec 10); runtime Claude
Code on the subscription login.
