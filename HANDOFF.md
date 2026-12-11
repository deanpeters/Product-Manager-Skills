## Current handoff — December 10, 2026

**Read [`10DEC26.md`](10DEC26.md) first.** v0.87 shipped the `storymap` activity plugin (the fix
for the Dec 7 unit-of-comparison failure below), and the first plugin-vs-plugin side-by-side ran
the same day: [readout](testbed/user-story-mapping/readouts/2026-12-10-plugin-vs-plugin/README.md).
The Dec 7 addendum below is history.

## Current handoff addendum — December 7, 2026

### Both Claude and Codex failed to compare apples to apples

Dean's correction: Jeff Patton offers a connected package of roughly 17 skills organized around
**the activity of user story mapping**. Both Claude and Codex framed their side-by-sides around
Dean's individual mapping skill or workshop entry point, without establishing an equivalent,
installable grouping of Dean's supporting skills. Making selected helpers available in a fresh
session improved the scope, but did not establish package-to-package parity. Four fresh sessions
addressed session separation; they did not resolve this unit-of-comparison problem.

The existing readouts remain evidence of those bounded trials. They cannot establish how the two
complete approaches compare as packaged experiences. Preserve them and their limitations; do not
retroactively relabel them as a fair package-to-package side-by-side.

### Next direction: an activity-focused story-mapping plugin

**Yes: assemble a coherent user-story-mapping plugin from the relevant skills in Dean's library.**
The point is equivalent support for the user's activity and outcomes, not matching Jeff's skill
count or stuffing the entire library into a package. Select by the job each skill supports.

The proposed package should preserve the library's strategy-first, pedagogic purpose and ABC
(Always Be Coaching). It should help Product Managers and Designers understand the problem,
choose outcomes, discover assumptions and alternatives, build shared understanding through a map,
and decide what to learn or do next. It must not reduce story mapping to generating backlog tickets.

Before implementing or running another side-by-side:

1. Map the complete user activity and intended strategic, learning, facilitation and execution
   outcomes to existing skills. Identify genuine gaps rather than assuming every capability exists.
2. Identify the supporting skills before packaging. Start with this candidate inventory, then check
   each skill's purpose, dependencies and contribution to the activity:
   - **Before mapping:** [`proto-persona`](skills/proto-persona/SKILL.md),
     [`jobs-to-be-done`](skills/jobs-to-be-done/SKILL.md),
     [`opportunity-solution-tree`](skills/opportunity-solution-tree/SKILL.md) and
     [`storyboard`](skills/storyboard/SKILL.md) for evidence-aware user context, jobs, desired
     outcomes, opportunities and the narrative leading into a map.
   - **Mapping and facilitation:** [`user-story-mapping`](skills/user-story-mapping/SKILL.md),
     [`user-story-mapping-workshop`](skills/user-story-mapping-workshop/SKILL.md) and
     [`workshop-facilitation`](skills/workshop-facilitation/SKILL.md). Guided Context Capture applies
     repo-wide, including individual skills; workshop orchestration adds context-sensitive use of
     related skills. Consult [the repo-wide practice](docs/guided-context-capture.md).
   - **After mapping, when relevant:** [`epic-hypothesis`](skills/epic-hypothesis/SKILL.md),
     [`user-story`](skills/user-story/SKILL.md) and
     [`user-story-splitting`](skills/user-story-splitting/SKILL.md) for testable hypotheses,
     actionable stories and smaller slices.
   Propose a focused membership and clear entry point, then package the selected canonical skills
   into an installable plugin. This inventory is a starting point, not a compulsory pipeline;
   use existing evidence instead of inventing personas or invoking every skill to fill a checklist.
3. Make Guided Context Capture available throughout. Distinguish the individual mapping entry
   from the workshop's facilitation and orchestration while giving both appropriate supporting
   capabilities. A non-software morning routine must not trigger invented epics or software stories.
4. Reuse the repository's existing plugin packaging conventions and canonical `skills/` sources
   (`scripts/build-plugins.py` and `pm-skills.config.yaml`). Determine the smallest extension needed
   for an activity-focused package; do not create another packaging or testing framework or edit
   generated plugin copies as the source of truth.
5. Define parity explicitly: package membership, entry point, mode, allowed supporting skills,
   supplied context, runtime and operator behavior. Distinguish installed-plugin behavior from
   manually supplied instructions. Equivalent opportunity to support the activity matters more
   than equal file counts or forced invocation of every helper.
6. Run two explicitly different types of side-by-side, in this order:
   - **Plugin versus plugin (apples to apples):** Jeff's connected plugin alongside Dean's equivalent
     activity-focused plugin. Record actual package versions, membership, entry points, mode and
     supporting-skill use. If native plugin deployment cannot be exercised in the chosen runtime,
     disclose that limit; loading instruction files alone does not establish installed-plugin parity.
   - **Skill versus skill (orange slice to orange slice):** identify skills that serve equivalent
     jobs and compare them at that scope. Declare any essential dependencies symmetrically and
     explain gaps where no direct counterpart exists. Do not substitute a whole plugin for one skill.
   Start **both types** with **“getting ready for the day” from Chapter 5 of Jeff Patton's
   *User Story Mapping***. Reuse the [source-backed morning-routine fixture](testbed/user-story-mapping/scenarios/fixtures/morning-routine-backbone.md)
   and canonical scenario material. Preserve the distinction between source facts, operator answers,
   proposals and unknowns; scenario slices are alternative contexts, not cumulative software releases.
7. Preserve the agreed reader-first format: concept and differentiation; audience outcomes and use case; observations;
   each actual story map on its own pages; then evidence, assumptions and dimension-level scoring.
   In both comparison types, learn from the deltas: strengths, weaknesses, delight, strategic and
   practical fit, and which plugin or skill helps with which at-work context. Scores may measure
   evidenced dimensions; never aggregate them into an overall winner or loser. No invented personas.

**Scope of this update:** record the correction and proposed next direction. No plugin has been
built or new side-by-side run by this handoff update. The earlier November handoff below is
historical; its release state and “nothing is in flight” wording are not the current task status.
The older `06DEC26.md` brief is historical too: its request to use Opus has been superseded by
Dean's instruction to work here in ChatGPT/Codex. Start the next session with the plugin-scope
reset above, not another run of the previous mismatched pairings.

---

# HANDOFF: end of the Nov 13, 2026 session

**State:** v0.86 released. Tag `v0.86` at `476ae12`, Build Release Artifacts green, 107 release assets. Library is **95 skills** (36 Component, 34 Interactive, 25 Workflow) + 6 commands. Last commit on main before this file: `476ae12`.

Read `CLAUDE.md` first (status block, conventions, validators), then this file. Earlier briefs: `12NOV26.md`, `10AUG26.md`, `17JUL26.md`.

## What happened this session (Nov 13)

1. **Lifecycle bundles** (v0.85): Determine, Discover, Define, Develop, Deliver, plus Drive; Core ships inside each. The mapping in `pm-skills.config.yaml` (`bundles:` + `core:`) is the single source of truth. `skills/` was NOT reorganized.
2. **Gap-fill** (12 skills after v0.85, shipped in v0.86): Discover/Dig (`survey-design-advisor`, `usage-data-investigation`, `discovery-habits-advisor`), Discover/Decode (`research-synthesis`, `assumption-mapping`), Develop/Drumbeat (`backlog-refinement-advisor`, `sprint-planning`, `release-readiness`), Drive/Delineate (`decision-rights-matrix`, `pm-role-charter`), Deliver/Deepen (`activation-design`, `retention-diagnostic-advisor`).
3. **Readability pass** per `docs/writing-for-our-readers.md`: README first screen is now a five-minute Practitioner path (badges and banner moved below it); `START_HERE.md` layered; `docs/INSTALL-CLAUDE-DESKTOP.md` and the generated `dist/README.md` (edit `scripts/build-dist.sh`, never the file) now carry the bold menu path, a success cue, and "don't upload the outer pack".
4. **`scripts/check-docs-style.py`** (new, runs in `validate-skills.sh`): hard-fails on "click here", stale "New in vX" lines, stale pack names outside an older-packs context, and menu paths in backticks. Jargon in the first 40 lines of Practitioner-facing files only warns (5 warnings remain, mostly "no terminal needed" reassurance; fine).
5. **v0.86 release:** version bump (`plugin.json` 0.86, marketplace 0.86.0, README badge and banner), release note `docs/announcements/2026-11-13-v0-86-the-everyday-work-of-product.md`, README What's New, announcements index, CLAUDE.md status. **Older packs 02-07 retired** (pack builder, dist shelf, packaging docs, links in the two suite summaries).
6. **Marketing drafts (in chat only, not saved in the repo):** a LinkedIn post, a ChatGPT image prompt for a single retro software box, and a six-box series prompt (one box per bundle, Drive spanning underneath). Angle: "the everyday work of product, now on the map"; agents are converging on installable bundles, so you pick your slice instead of all 95 skills.

## Rules Dean set this session (do not regress)

- **Never mention the sibling framework repo** (or its name) in repo docs, skills, commits, or generated output. Skills adapted from it must read as original to THIS repo. Details live in session memory (`no-pm-star-mentions`). Never commit a denylist of the term.
- **Commits and pushes happen only when Dean says so.** The auto-mode classifier also blocks them without an explicit allow. Tags are the same: Dean approved `v0.86` explicitly.
- **Do not make unverified industry claims in announcements.** The v0.86 note was trimmed to what the repo's own install guides support (Claude Code plugins, Codex `.agents/skills`, OpenCode reading `SKILL.md`). If Dean supplies a citable OpenAI or Anthropic announcement, the note can sharpen.
- **No "approve each list" shortcuts:** Dean wants lists of new skills proposed before building. During "close the gaps" I built Develop, Drive and Deliver skills from my own lists and disclosed it; Dean did not object, but propose first next time.

## How to work in this repo (gotchas that bit us)

- **Drift loop after any skill or count change:** `python3 scripts/build-plugins.py` → `python3 scripts/generate-catalog.py` → `bash scripts/build-dist.sh` → `bash scripts/validate-skills.sh` → `python3 scripts/check-dist-freshness.py` → `python3 scripts/check-library-drift.py`. A version bump makes `plugins/` stale, so run `build-plugins.py` first or validation aborts the dist build.
- **Prose counts are guarded** (README badge, banner, tagline, heading, pack table, CLAUDE.md, marketplace description). The banner line is exactly 70 characters.
- **New skill checklist:** frontmatter (`type`, `theme`, `best_for`, `scenarios`, `estimated_time`, `argument-hint`; description ≤ 200 chars with "Use when"), anatomy (Purpose, Input, Key Concepts, Application, Examples, Common Pitfalls, References), a `**Default entry mode:**` line on facilitated skills (copy `eol-process`), `template.md` + two-domain examples for Component and Workflow skills (Fieldlight SaaS, Northfield industrial), a home in `pm-skills.config.yaml`, a hand-added `marketplace.json` entry. `scripts/check-bundles.py --write-navigator` refreshes the navigator map.
- `dist/*.zip` shows modified after every rebuild (embedded timestamps). Commit them only when the content changed; `check-dist-freshness.py` is content-level.
- Release flow: tag `vX.YY` (no `.0`), push the tag, the workflow publishes assets.

## Working tree

- `hermes-pilot/` is untracked and Dean's call. Do not touch or commit it.
- `HANDOFF.md` (this file) is uncommitted. Repo convention for briefs is `DDMMMYY.md`; consider renaming to `13NOV26.md` when committing.

## What's next (nothing is in flight)

Unrequested ideas, in rough order of Dean's likely interest:
1. **Save the marketing drafts** (LinkedIn post, image prompts) into `docs/announcements/` if Dean wants them kept; currently they exist only in the chat.
2. **Reconcile duplicate frameworks** (Porter's, Ansoff, Lean UX) across repos.
3. **More Discover and Develop depth.**
4. **Optional per-bundle Codex and Cursor manifests and slash commands.**
5. **Docs readability, remaining:** audit the other "Using PM Skills with…" guides for developer-only phrasing (the checker's warnings are the starting list); the em-dash question is deliberately deferred.

**Open GitHub items:** #25 (Chinese navigator proposal, scope decision for Dean); PR #20 (OpenCode) was closed with credit earlier; #27 answered via `LICENSING.md`; #12 closed in v0.85.
