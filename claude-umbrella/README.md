# Product Manager Skills: Claude umbrella skill

This folder packages the whole Product Manager Skills library as **one Claude skill**, with additions made in this fork. Instead of installing dozens of separate skills, you install one file. Claude reads a short index first, then opens only the framework it needs.

**Download:** [`dist/product-manager-skills.skill`](dist/product-manager-skills.skill)

## What is inside

- **79 sub-skills**: the 77 upstream frameworks, plus `ui-design` and `interactive-prototype`
- **9 workflows**: the 6 upstream command workflows (`/discover`, `/strategy`, `/write-prd`, `/prioritize`, `/plan-roadmap`, `/leadership-transition`), plus `/design-ui`, `/prototype` and `/idea-to-product`

## Install in Claude (web or desktop)

1. Download `dist/product-manager-skills.skill`.
2. In Claude, open **Settings > Capabilities > Skills** and upload the file. Code execution must be enabled for skills.
3. If you previously installed individual skills from this library, remove them so each framework exists only once.
4. In a new chat, try:

```text
/idea-to-product A food delivery app for office workers in Dhaka
```

Slash commands do not run outside Claude Code, but this skill recognises the workflow names and runs the matching workflow.

## What this fork adds

| Addition | Type | What it does |
|---|---|---|
| `ui-design` | Sub-skill | Turns an idea, PRD or user stories into designed pages and app screens: brief, screen inventory traced to stories, flows, per-screen specs, visual direction, and a mockup (Claude's Design canvas or HTML) |
| `interactive-prototype` | Sub-skill | Turns designs or stories into a clickable, self-contained HTML prototype with working navigation, forms and fake data, presenter helpers (Restart, Show hotspots) and a usability test script |
| `/design-ui` | Workflow | Designs pages or app screens, grounded in persona, positioning and stories |
| `/prototype` | Workflow | Builds the interactive prototype and test script, designing first if needed |
| `/idea-to-product` | Workflow | Lean Canvas or idea > problem and persona > **market analysis** (landscape, TAM/SAM/SOM, competitors) > positioning > MVP PRD with a Market Analysis section > story map > UI design > optional prototype |

## How the package is built

Claude refuses to save a skill with more than 200 files, and the library has more than that. `build.py` keeps every word of content but reduces the file count:

- each sub-skill's `SKILL.md` becomes `GUIDE.md`, so the only `SKILL.md` is the router
- each sub-skill's `examples/` folder is merged into one `examples.md`
- all workflows are merged into one `workflows.md`
- the router `SKILL.md` is generated with a grouped index of every sub-skill and workflow

The source of truth stays in the upstream folders (`skills/`, `commands/`) and in `claude-umbrella/extras/`. Do not edit the built package by hand.

### Rebuild

```bash
pip install pyyaml && python3 claude-umbrella/build.py
```

The build stops with a clear message if upstream adds a skill that is not yet placed in a group (edit `GROUPS` in `build.py`), if the router description exceeds 1,024 characters, or if the package would exceed 200 files.

### Add your own sub-skill or workflow

- Sub-skill: add `extras/skills/<name>/GUIDE.md` (with `name` and `description` frontmatter) and optional `template.md` and `examples/`. Add the name to `EXTRA_SKILLS` and to a group in `GROUPS`.
- Workflow: add `extras/workflows/<name>.md` (with `name`, `description` and `uses` frontmatter), then add the name to `EXTRA_WORKFLOWS` and `WORKFLOW_ORDER`.

## Credits and licence

The Product Manager Skills library is created and maintained by **Dean Peters**: [github.com/deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills). All 77 original frameworks and 6 original workflows are his work.

This fork, maintained by Mizanur Rahman, adds the umbrella packaging, the `ui-design` and `interactive-prototype` sub-skills, and the `/design-ui`, `/prototype` and `/idea-to-product` workflows.

Everything here, including the additions, is licensed under [CC BY-NC-SA 4.0](../LICENSE), the same licence as the original: credit the original author, non-commercial use only, and share adaptations under the same licence.
