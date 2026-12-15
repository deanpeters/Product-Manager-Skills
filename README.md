<a id="pmskills"></a>

# Product Manager Skills

**Ready-made PM skills for your AI assistant.** A *skill* is a short instruction file that teaches an AI how to do one PM job the way a pro would, such as writing a PRD or mapping stakeholders, so you stop re-explaining your process every time.

## Try it in five minutes

1. Download the [starter pack](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-skills-starter-pack.zip) and unzip it.
2. In Claude, open **Settings → Capabilities → Skills** and upload one skill ZIP from inside the folder. Using Claude Code, Codex or something else? Jump to [Get Started](#get-started).
3. Start a chat and paste this, swapping in your own details:

```text
Which of these skills fits what's on my desk this week? Here's the situation: [one or two sentences].
```

You should see Claude name the skill it is using and start asking you questions. Arriving empty-handed is fine: the skills ask for what they need.

---

[![GitHub stars](https://img.shields.io/github/stars/deanpeters/Product-Manager-Skills?style=flat-square)](https://github.com/deanpeters/Product-Manager-Skills/stargazers) [![GitHub forks](https://img.shields.io/github/forks/deanpeters/Product-Manager-Skills?style=flat-square)](https://github.com/deanpeters/Product-Manager-Skills/forks) [![GitHub watchers](https://img.shields.io/github/watchers/deanpeters/Product-Manager-Skills?style=flat-square)](https://github.com/deanpeters/Product-Manager-Skills/watchers) [![Contributors](https://img.shields.io/github/contributors/deanpeters/Product-Manager-Skills?style=flat-square)](https://github.com/deanpeters/Product-Manager-Skills/graphs/contributors) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)

[![Version](https://img.shields.io/badge/version-v0.87-blue?style=flat-square)](https://github.com/deanpeters/Product-Manager-Skills/releases/latest) ![Skills](https://img.shields.io/badge/skills-98-informational?style=flat-square) [![Last commit](https://img.shields.io/github/last-commit/deanpeters/Product-Manager-Skills?style=flat-square)](https://github.com/deanpeters/Product-Manager-Skills/commits/main) [![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-Plugin%20Marketplace-5C4EE5?style=flat-square)](https://code.claude.com/docs/en/plugin-marketplaces)

```text
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║   ██████╗ ███╗   ███╗    ███████╗██╗  ██╗██╗██╗     ██╗     ███████╗
║   ██╔══██╗████╗ ████║    ██╔════╝██║ ██╔╝██║██║     ██║     ██╔════╝
║   ██████╔╝██╔████╔██║    ███████╗█████╔╝ ██║██║     ██║     ███████╗
║   ██╔═══╝ ██║╚██╔╝██║    ╚════██║██╔═██╗ ██║██║     ██║     ╚════██║
║   ██║     ██║ ╚═╝ ██║    ███████║██║  ██╗██║███████╗███████╗███████║
║   ╚═╝     ╚═╝     ╚═╝    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚══════╝
║                                                                    ║
║   98 battle-tested skills + 6 command workflows                    ║
║   Claude Code • Cursor • Codex  • n8n • OpenClaw • and more ...    ║
║                                                                    ║
║   v0.87 • December 10, 2026 • CC BY-NC-SA 4.0                      ║
╚════════════════════════════════════════════════════════════════════╝
```

**98 battle-tested PM frameworks, ready for Claude, Codex, ChatGPT, and any agent that can read structured knowledge.**

---


## Why This Exists

Generic AI output is a PM's worst enemy. When you tell your agent "write a PRD" without shared context, you get a generic document that no stakeholder trusts and no engineer can act on.

This library gives both you and your AI agent the same professional foundation: the *why* behind each framework, the failure modes to avoid, and the judgment to apply them correctly. You stop repeating yourself. Your agent stops guessing. The work gets better.

**The goal is dual — functional and pedagogic in equal measure.** Skills equip agents to do PM work at a professional level, and they teach the human PM the reasoning behind each framework — so you can explain it, adapt it, and pass it on. Neither is a byproduct of the other.


---

## Get Started

Choose your setup:

| I use... | Get this | Notes |
|---|---|---|
| Claude Desktop or Claude Web | [`pm-skills-starter-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-skills-starter-pack.zip) | Unzip, then upload the individual skill ZIPs to Claude Skills |
| Claude Code | Plugin marketplace | `/plugin marketplace add deanpeters/Product-Manager-Skills`, then `/plugin install product-manager-skills@pm-skills` for everything, or one lifecycle bundle at a time (see [Browse by lifecycle](#browse-by-lifecycle)) |
| Codex | [`pm-skills-codex.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-skills-codex.zip) | Installs `.agents/skills` and `AGENTS.md` |
| OpenCode | Copy `skills/*` to `~/.config/opencode/skills/` (or reuse the Codex ZIP) | OpenCode reads our `SKILL.md` format as-is. See the [install guide](docs/INSTALL-OPENCODE.md) |
| Not sure | [`pm-skills-starter-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-skills-starter-pack.zip) | Start here |

**All downloads:** [GitHub Releases](https://github.com/deanpeters/Product-Manager-Skills/releases/latest)

### Start here by situation

Don't know where to begin? Find the line that sounds like your week. Each route is **a suggested order, not a pipeline** — every skill runs on its own, so skip ahead, reorder, or stop after one. The first prompt is real: paste it, swap in your details, and go.

| If this is you... | Try, in this order | Time | Paste this first |
|---|---|---|---|
| **"I have an idea and I don't know if it's real."** | [problem-framing-canvas](skills/problem-framing-canvas/SKILL.md) → [discovery-interview-prep](skills/discovery-interview-prep/SKILL.md) → [pol-probe-advisor](skills/pol-probe-advisor/SKILL.md) | ~1–1.5 hr | `Frame this problem: field sales reps 'don't use the CRM' and leadership wants gamification.` |
| **"A request or mandate just landed on my desk."** | [incoming-request-advisor](skills/incoming-request-advisor/SKILL.md) → [stakeholder-mapping](skills/stakeholder-mapping/SKILL.md) → [prioritization-advisor](skills/prioritization-advisor/SKILL.md) | ~1 hr | `My VP DM'd me: "Any chance the dashboard redesign lands next sprint? Board's asking." Analyze this before I reply.` |
| **"I need to understand the market, fast."** | [market-landscape-scan](skills/market-landscape-scan/SKILL.md) → [competitive-research-snapshot](skills/competitive-research-snapshot/SKILL.md) → [swot-analysis](skills/swot-analysis/SKILL.md) | ~1–2 hr | `Run a market landscape scan on [your market], and tell me the decision it should support.` |
| **"We keep getting compared and losing."** | [positioning-workshop](skills/positioning-workshop/SKILL.md) → [roadmap-planning](skills/roadmap-planning/SKILL.md) *(going bigger: [product-strategy-session](skills/product-strategy-session/SKILL.md), a 2–4 week workflow)* | ~2–3 hr | `Run a positioning workshop for our API monitoring tool — we keep getting compared to Datadog and losing.` |
| **"Time to write it down."** | [prd-development](skills/prd-development/SKILL.md) → [epic-breakdown-advisor](skills/epic-breakdown-advisor/SKILL.md) → [user-story](skills/user-story/SKILL.md) | ~1.5–3 hr | `Build a PRD for self-serve workspace provisioning — here are my discovery notes and the OKR it ladders to.` |
| **"Our product is getting old."** | [lifecycle-play-advisor](skills/lifecycle-play-advisor/SKILL.md) → [eol-readiness-advisor](skills/eol-readiness-advisor/SKILL.md) → [eol-process](skills/eol-process/SKILL.md) | ~30–50 min to a decision | `Help me decide what to do with [product]. Here's what makes me think it's fading: [signals].` |
| **"I'm stepping up a level."** | [director-readiness-advisor](skills/director-readiness-advisor/SKILL.md) *or* [vp-cpo-readiness-advisor](skills/vp-cpo-readiness-advisor/SKILL.md) — pick by where you're headed | ~10–20 min | `I'm 60 days into a Director role and my old peers now report to me — it's awkward and I'm still doing PM work. Coach me.` |
| **"I'm new here, or not sure."** | The [Starter pack](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-skills-starter-pack.zip) — six skills across the craft | — | Install it, then ask: `Which of these skills fits what's on my desk this week?` |

**Why these orders (so you can break them on purpose):**

- **Idea → problem → people → probe.** Name the problem before you ask anyone about it, and ask people before you build anything. The probe comes last because it's the most expensive of the three.
- **Request → decode → map → decide.** Understand what's really being asked before replying, know who else is in the room, *then* ask where it fits. Prioritizing first is how a loud VP becomes your roadmap.
- **Market → competitors → SWOT.** Evidence first, framework last. SWOT on top of no research is opinion with a 2×2 around it.
- **Positioning → roadmap.** Decide who you're for and why you win before choosing what to build. The strategy session is the full-length version when the question is bigger than a quarter.
- **PRD → epics → stories.** The *why* first, then slices, then the smallest writeable pieces. Writing stories first is how a backlog loses its reason.
- **Aging → play → readiness → process.** The first skill may say **"nothing yet"** — extending or harvesting is a legitimate answer, and starting here does not commit you to a sunset.

### Browse by lifecycle

Product work unfolds in an order: set the outcome before you investigate, investigate before you define, define before you build. The library follows that arc in five bundles, with a sixth that runs underneath all of them. It's a cycle, not a pipeline, so you will loop back, and every skill still runs on its own.

| Bundle | The question it answers | Start with | Claude Code install |
|---|---|---|---|
| **Determine** | What are we trying to achieve, and what is the market doing? | [product-strategy-session](skills/product-strategy-session/SKILL.md), [market-landscape-scan](skills/market-landscape-scan/SKILL.md), [business-health-diagnostic](skills/business-health-diagnostic/SKILL.md) | `/plugin install pm-determine@pm-skills` |
| **Discover** | What is the real problem? | [problem-framing-canvas](skills/problem-framing-canvas/SKILL.md), [discovery-interview-prep](skills/discovery-interview-prep/SKILL.md) | `/plugin install pm-discover@pm-skills` |
| **Define** | Is this solution worth building, and how do we position it? | [pol-probe-advisor](skills/pol-probe-advisor/SKILL.md), [positioning-statement](skills/positioning-statement/SKILL.md) | `/plugin install pm-define@pm-skills` |
| **Develop** | How do we turn the chosen solution into buildable work? | [prd-development](skills/prd-development/SKILL.md), [user-story](skills/user-story/SKILL.md), [prioritization-advisor](skills/prioritization-advisor/SKILL.md) | `/plugin install pm-develop@pm-skills` |
| **Deliver** | How do we price it, take it to market, and retire it well? | [finance-based-pricing-advisor](skills/finance-based-pricing-advisor/SKILL.md), [lifecycle-play-advisor](skills/lifecycle-play-advisor/SKILL.md) | `/plugin install pm-deliver@pm-skills` |
| **Drive** | How do I work with stakeholders and grow my career? | [stakeholder-mapping](skills/stakeholder-mapping/SKILL.md), [director-readiness-advisor](skills/director-readiness-advisor/SKILL.md) | `/plugin install pm-drive@pm-skills` |

**Running a story mapping session?** Install the activity plugin instead: `/plugin install storymap@pm-skills`, then start with `/storymap:user-story-mapping-workshop`. It walks the whole activity (frame, empathize, open up, position, map and split, envision, surface assumptions, stories, roadmap) and offers each skill as a stop along the way.

**Not sure which bundle?** Ask the [pm-skills-navigator](skills/pm-skills-navigator/SKILL.md): describe what's on your desk, and in about five minutes it tells you where the work really is and which skill to open first.

Every bundle includes a few shared helper skills (the facilitation rulebook and the navigator among them), so each works installed alone. The full list, grouped by bundle and by the smaller "motions" inside each, is in [catalog/skills-by-bundle.md](catalog/skills-by-bundle.md).

*Why this order?* Skipping ahead is how teams build the right thing for the wrong problem. Naming the outcome first gives discovery a target, and discovery gives definition something real to test.

**On Claude Desktop or Web?** Download the bundle pack that matches your phase, or grab single skills from the [download shelf](dist/).

### Lifecycle bundle packs for Claude Desktop / Web

Each pack is a ZIP of upload-ready skill ZIPs. Unzip it, then upload the skills to Claude Skills:

| Pack | Download | What's inside |
|---|---|---|
| Starter | [`pm-skills-starter-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-skills-starter-pack.zip) | Six core skills across the craft. The best first download |
| Determine | [`pm-determine-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-determine-pack.zip) | Strategy, finance, market intelligence, customer context (24 skills) |
| Discover | [`pm-discover-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-discover-pack.zip) | Interviews, surveys, usage data, synthesis, assumptions, problem framing, opportunity trees, journey maps (12 skills) |
| Define | [`pm-define-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-define-pack.zip) | Hypotheses, probes, experiments, positioning (10 skills) |
| Develop | [`pm-develop-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-develop-pack.zip) | PRDs, stories, prioritization, roadmaps, sprint and release rituals, AI agents (18 skills) |
| Deliver | [`pm-deliver-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-deliver-pack.zip) | Launch plans, messaging, sales enablement, pricing, channels, post-launch metrics, activation and retention, and the end-of-life suite (18 skills) |
| Drive | [`pm-drive-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/pm-drive-pack.zip) | Stakeholders, decision rights, influence, and career transitions (11 skills) |
| All skills | [`99-all-skills-pack.zip`](https://github.com/deanpeters/Product-Manager-Skills/releases/latest/download/99-all-skills-pack.zip) | All 98 skills |

The older themed packs (`02-discovery` through `07-lifecycle-eol`) were retired in v0.86. Every skill in them lives in a lifecycle pack above.

### Install guides

- [Claude Desktop / Web](docs/INSTALL-CLAUDE-DESKTOP.md)
- [Claude Code](docs/INSTALL-CLAUDE-CODE.md)
- [Codex](docs/INSTALL-CODEX.md)
- [OpenCode](docs/INSTALL-OPENCODE.md)
- [Platform chooser for non-technical PMs](docs/PM%20Skills%20Rule-of-Thumb%20Guide.md)

---


## Try It First — Streamlit (beta)

Not ready to wire skills into your agent setup? Run the local playground first and kick the tires in your browser.

```bash
pip install -r app/requirements.txt
streamlit run app/main.py
```

What you can do:
- **Learn** — browse setup and integration paths without leaving the app
- **Find My Skill** — describe your situation in plain English and get recommended skills
- **Run Skills** — run a skill with your own scenario once you know what you want

Multi-provider support: Anthropic, OpenAI, Ollama. API keys via environment variables only (no in-app key entry).

Docs: [`app/STREAMLIT_INTERFACE.md`](app/STREAMLIT_INTERFACE.md) · [`app/.env.example`](app/.env.example)

Feedback welcome via [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues) or [LinkedIn](https://linkedin.com/in/deanpeters).

---

## What You Can Get Done

Navigate by what you're actually trying to accomplish:

**Framing and strategy**
- [problem-framing-canvas](skills/problem-framing-canvas/SKILL.md) — MITRE's Look Inward / Look Outward / Reframe sequence; stops teams from solving the wrong problem
- [positioning-statement](skills/positioning-statement/SKILL.md) — Geoffrey Moore's template for defining who you serve, what you solve, and how you're different
- [product-strategy-session](skills/product-strategy-session/SKILL.md) — full strategy arc: positioning → problem framing → solution exploration → roadmap (2-4 weeks)

**Stakeholder alignment**
- [stakeholder-identification](skills/stakeholder-identification/SKILL.md) — map every stakeholder before engaging anyone: broad brainstorm → allies/audiences/influencers → R/P/D marking → equity lens → narrow to priority targets
- [stakeholder-mapping](skills/stakeholder-mapping/SKILL.md) — run two complementary grids (Power × Interest for engagement strategy; Impact × Power for whose voice to elevate) and compare to find the gaps
- [stakeholder-engagement-advisor](skills/stakeholder-engagement-advisor/SKILL.md) — per-stakeholder engagement planning: diagnoses their profile and context, then delivers tailored message framing, medium, cadence, and a named next action

**Customer discovery and research**
- [discovery-interview-prep](skills/discovery-interview-prep/SKILL.md) — plans Mom Test-style interviews based on your research goals
- [opportunity-solution-tree](skills/opportunity-solution-tree/SKILL.md) — generates opportunities and solutions, then recommends the best proof-of-concept to test first
- [discovery-process](skills/discovery-process/SKILL.md) — complete discovery cycle: frame → research → synthesize → validate (3-4 weeks)

**Prioritization and roadmapping**
- [prioritization-advisor](skills/prioritization-advisor/SKILL.md) — asks 3-5 questions about your context, then recommends RICE, ICE, Kano, or the right alternative
- [epic-breakdown-advisor](skills/epic-breakdown-advisor/SKILL.md) — splits large epics using Richard Lawrence's 9 patterns
- [roadmap-planning](skills/roadmap-planning/SKILL.md) — gather inputs → define epics → prioritize → sequence → communicate (1-2 weeks)

**Writing PM deliverables**
- [user-story](skills/user-story/SKILL.md) — Mike Cohn format + Gherkin acceptance criteria, with anti-patterns
- [prd-development](skills/prd-development/SKILL.md) — structured PRD: problem → personas → solution → metrics → stories (2-4 days)
- [press-release](skills/press-release/SKILL.md) — Amazon Working Backwards: clarify product vision before writing a line of spec

**Validation and experimentation**
- [pol-probe-advisor](skills/pol-probe-advisor/SKILL.md) — recommends which prototype type to run based on your hypothesis and risk level
- [pol-probe](skills/pol-probe/SKILL.md) — template for documenting lightweight validation experiments before building

**Finance and growth**
- [business-health-diagnostic](skills/business-health-diagnostic/SKILL.md) — diagnoses SaaS health across growth, retention, efficiency, and capital using your real metrics
- [organic-growth-advisor](skills/organic-growth-advisor/SKILL.md) — McKinsey Growth Pyramid triage: diagnoses whether your constraint is in new segments, geographies, channels, or products
- [feature-investment-advisor](skills/feature-investment-advisor/SKILL.md) — build / don't build recommendation using revenue impact, cost, ROI, and strategic value

**Market and competitive intelligence**
- [intel-discipline-advisor](skills/intel-discipline-advisor/SKILL.md) — start here: triages the question on your desk into the right intelligence disciplines, cadence, and executing skill
- [competitive-analysis-process](skills/competitive-analysis-process/SKILL.md) — the six-step umbrella: landscape → product comparison → customer needs → business baseline → positioning → strategic direction
- The investigation chain: [market-landscape-scan](skills/market-landscape-scan/SKILL.md) → [competitive-research-snapshot](skills/competitive-research-snapshot/SKILL.md) → [competitive-intel-watch](skills/competitive-intel-watch/SKILL.md) → [battle-card-builder](skills/battle-card-builder/SKILL.md) — each consumes the prior's schema, so research becomes a cadence instead of a one-off deck
- [tam-sam-som-calculator](skills/tam-sam-som-calculator/SKILL.md) — market sizing three ways: your own numbers, guided interview, or autonomous bottom-up research a skeptical CFO can attack one assumption at a time

**Aging products: extend, replace, or retire**
- [lifecycle-play-advisor](skills/lifecycle-play-advisor/SKILL.md) — start here when a product stops growing: seven transition questions establish the stage, then it picks the play — extend, replace, or retire — and tells you when the honest answer is "nothing yet"
- [product-lifecycle-plays](skills/product-lifecycle-plays/SKILL.md) — the framework behind that call: the PLC strategy grid, the seven replacement hazards, and a risk register whose last column asks *what is Plan B?*
- [eol-process](skills/eol-process/SKILL.md) — the whole sunset in six phases, decide → align → plan → prepare → announce → close, including the post-EOL review everyone skips
- The EOL chain: [eol-readiness-advisor](skills/eol-readiness-advisor/SKILL.md) → [eol-stakeholder-sequence](skills/eol-stakeholder-sequence/SKILL.md) → [eol-checklist](skills/eol-checklist/SKILL.md) → [eol-internal-enablement](skills/eol-internal-enablement/SKILL.md) → [eol-message](skills/eol-message/SKILL.md) — every one runs standalone, sized Light/Standard/Heavy by you

**Career and leadership transitions**
- [director-readiness-advisor](skills/director-readiness-advisor/SKILL.md) — coaches PMs through the PM→Director shift across four situations: preparing, interviewing, newly landed, recalibrating
- [vp-cpo-readiness-advisor](skills/vp-cpo-readiness-advisor/SKILL.md) — coaches Directors through VP/CPO transition, including a CEO interview framework for evaluating roles before you accept
- [executive-onboarding-playbook](skills/executive-onboarding-playbook/SKILL.md) — 30-60-90 day diagnostic playbook for VP/CPO transitions

**AI product work**
- [ai-shaped-readiness-advisor](skills/ai-shaped-readiness-advisor/SKILL.md) — assesses whether you're automating tasks (AI-first) or redesigning how you work (AI-shaped), then tells you which competency to build first
- [context-engineering-advisor](skills/context-engineering-advisor/SKILL.md) — diagnoses context stuffing vs. context engineering and guides memory architecture for AI-powered products
- [agent-orchestration-advisor](skills/agent-orchestration-advisor/SKILL.md) — guides multi-agent workflow design across four dimensions
- [ai-evaluation-plan](skills/ai-evaluation-plan/SKILL.md) — turns real failures into pass/fail checks and a release gate, so you know an AI feature is good enough to ship


---

## 98 Skills, 3 Types

Skills are organized in three tiers that build on each other:

```
┌────────────────────────────────────────────────────────┐
│  WORKFLOW SKILLS (25)                                  │
│  Complete end-to-end PM processes (days to weeks)      │
│  Example: run a full discovery cycle or write a PRD    │
└────────────────────────────────────────────────────────┘
                       ↓ orchestrates
┌────────────────────────────────────────────────────────┐
│  INTERACTIVE SKILLS (34)                               │
│  Guided discovery — 3-5 questions, then recommendations│
│  Example: "Which prioritization framework fits here?"  │
└────────────────────────────────────────────────────────┘
                       ↓ uses
┌────────────────────────────────────────────────────────┐
│  COMPONENT SKILLS (39)                                 │
│  Templates for specific PM deliverables (30-90 min)    │
│  Example: write a user story with acceptance criteria  │
└────────────────────────────────────────────────────────┘
```

**Interactive skills use an Adaptive Decision Ladder.** Instead of dumping a framework at you, an interactive skill asks 3-5 targeted questions about your specific context, then offers numbered recommendations — each with a clear "use this when" rationale. You pick a path. The skill executes it and explains the *why* as it goes. If you want to just learn the framework without doing the work, you can ask that too — the skill coaches you either way. This is ABC — Always Be Coaching — in practice.

**Full catalog:** [by type](catalog/skills-by-type.md) or [by lifecycle bundle](catalog/skills-by-bundle.md), all 98 skills with descriptions, or browse `skills/` directly.

---

## How a Skill File Works

Every `SKILL.md` follows the same structure:

| Section | What it contains |
|---|---|
| **Frontmatter** | `name`, `description`, `type`, `intent`, `best_for`, `scenarios` |
| **Purpose** | What this skill does and when to reach for it |
| **Input** | What you *can* bring (with example invocations) — inline input is used, not re-asked, and arriving empty-handed is fine: the skill walks you through it |
| **Key Concepts** | Frameworks, definitions, anti-patterns — with vocabulary explained |
| **Application** | Step-by-step instructions an agent (or human) can follow |
| **Examples** | Real-world cases showing both good and bad versions |
| **Common Pitfalls** | Named failure modes with consequences and corrections |
| **References** | Related skills and external frameworks |

The `best_for` frontmatter field lists 3-5 specific scenarios where the skill is most useful — helpful for quickly scanning whether a skill fits your situation.

**Why no `$ARGUMENTS` templating?** Other skill libraries use Claude Code's `$ARGUMENTS` substitution for input. We deliberately don't: it only expands in Claude Code (it renders as literal syntax in Claude Desktop/Web, Codex, and the Streamlit playground), and it teaches the human reader nothing. Instead, every skill has a plain-language `## Input` section that works on every runtime — and makes clear you can show up with full context, partial context, or nothing at all and be guided through the rest. Full rationale in [CONTRIBUTING.md](CONTRIBUTING.md).

**Guided Context Capture.** Every interactive skill gathers context the same way. You can go one question at a time, paste what you know, or say "best guess." A pasted dump gets read back to you as Known / Assumed / Missing / Conflicting before any question is asked. You get a recap before anything is generated. Decisions come as a ranked ladder (Recommended first, real alternatives with tradeoffs), and you make the call. The skill never re-asks what you already said or passes a guess off as a fact. Guided is the default opening; change it library-wide or per skill in [`pm-skills.config.yaml`](pm-skills.config.yaml). How it works and why: [docs/guided-context-capture.md](docs/guided-context-capture.md).

---

## Works With

Claude Code · Claude Desktop · Claude Web · OpenAI Codex · ChatGPT · Cursor · Windsurf · n8n · LangFlow · CrewAI · Gemini · OpenCode · any agent that reads structured markdown

See [docs/Platform Guides for PMs.md](docs/Platform%20Guides%20for%20PMs.md) for platform-specific setup.

---

## Docs

| Document | Purpose |
|---|---|
| [Using PM Skills 101](docs/Using%20PM%20Skills%20101.md) | Beginner-friendly orientation — setup without technical overload |
| [Platform Guides for PMs](docs/Platform%20Guides%20for%20PMs.md) | Tool-by-tool setup chooser for every supported platform |
| [Using PM Skills with Claude](docs/Using%20PM%20Skills%20with%20Claude.md) | Claude Code + GitHub ZIP upload for Claude Desktop/Web |
| [Using PM Skills with Codex](docs/Using%20PM%20Skills%20with%20Codex.md) | Local workspace + GitHub-connected Codex on ChatGPT |
| [Using PM Skills with ChatGPT](docs/Using%20PM%20Skills%20with%20ChatGPT.md) | GitHub app, Custom GPT Knowledge, and Project-based usage |
| [Using PM Skills with Slash Commands 101](docs/Using%20PM%20Skills%20with%20Slash%20Commands%20101.md) | Turn skills into reusable slash commands like `/pm-story` |
| [Add-a-Skill Utility Guide](docs/Add-a-Skill%20Utility%20Guide.md) | End-to-end guide for generating and validating new skills |
| [Market Intelligence Suite Summary](docs/Market%20Intelligence%20Suite%20Summary.md) | The 14-skill competitive/market research suite: disciplines, chain, and which skill to run when |
| [Lifecycle & EOL Suite Summary](docs/Lifecycle%20and%20EOL%20Suite%20Summary.md) | The 8-skill lifecycle/sunset suite: the three plays, the EOL chain, and right-sizing |
| [Building PM Skills](docs/Building%20PM%20Skills.md) | How raw PM content gets distilled into agent-ready skills |
| [START_HERE.md](START_HERE.md) | 60-second onboarding for local repo users |

---

## What's New

**v0.87 — December 10, 2026 · Story Mapping, Start to Finish**
- **A new kind of plugin: `storymap`.** One activity, walked as a chain of 16 skills. Install with `/plugin install storymap@pm-skills`, start with `/storymap:user-story-mapping-workshop`; every skill still runs on its own
- **Boulders, rocks, stones:** activities break into 1-4 steps (epics), steps into 1-4 tasks (user stories), using Richard Lawrence's splitting patterns as the hammer. Now / Next / Later lanes hold the user stories
- **Two new skills:** [`competitive-matrix`](skills/competitive-matrix/SKILL.md) (benefit vs. true differentiation, against every real alternative, including the spreadsheet someone built in 2015) and [`now-next-later-roadmap`](skills/now-next-later-roadmap/SKILL.md) (business outcome → product outcomes → epics; leave 40-50% of capacity for walk-ins)
- **Visuals you can open and print:** the story map, the opportunity solution tree, and the roadmap now come out as self-contained HTML pages, each with a worked example
- Library at **97 skills** · full story in the [release note](docs/announcements/2026-12-10-v0-87-story-mapping-start-to-finish.md)

**v0.86 — November 13, 2026 · The Everyday Work of Product, Now on the Map**
- **12 new skills fill the map:** Discover gains *Dig* ([`survey-design-advisor`](skills/survey-design-advisor/SKILL.md), [`usage-data-investigation`](skills/usage-data-investigation/SKILL.md), [`discovery-habits-advisor`](skills/discovery-habits-advisor/SKILL.md)) and *Decode* ([`research-synthesis`](skills/research-synthesis/SKILL.md), [`assumption-mapping`](skills/assumption-mapping/SKILL.md)); Develop gains *Drumbeat* ([`backlog-refinement-advisor`](skills/backlog-refinement-advisor/SKILL.md), [`sprint-planning`](skills/sprint-planning/SKILL.md), [`release-readiness`](skills/release-readiness/SKILL.md)); Drive gains *Delineate* ([`decision-rights-matrix`](skills/decision-rights-matrix/SKILL.md), [`pm-role-charter`](skills/pm-role-charter/SKILL.md)); Deliver gains *Deepen* ([`activation-design`](skills/activation-design/SKILL.md), [`retention-diagnostic-advisor`](skills/retention-diagnostic-advisor/SKILL.md))
- **Pick your slice, not all 95:** agents are converging on installable plugins and bundles, so the lifecycle bundles let you install what matches your work
- **Easier to start:** a five-minute path on the README's first screen, a layered `START_HERE.md`, a clearer Desktop install, and a docs style guard
- **Older packs `02`-`07` retired;** every skill in them lives in a lifecycle bundle
- Library at **95 skills** · full story in the [release note](docs/announcements/2026-11-13-v0-86-the-everyday-work-of-product.md)

**v0.85 — November 13, 2026 · Lifecycle Bundles, a Navigator, and the Go-to-Market Gap Filled**
- **Six installable lifecycle bundles** that follow the product arc: Determine, Discover, Define, Develop, Deliver, plus Drive (stakeholders and career) underneath. Install one with `/plugin install pm-define@pm-skills`, or download its pack for Claude Desktop. Every skill still runs on its own
- **[`pm-skills-navigator`](skills/pm-skills-navigator/SKILL.md):** describe what's on your desk and get routed to the right phase and skill
- **Go-to-market, filled:** [`launch-plan`](skills/launch-plan/SKILL.md), [`launch-metrics`](skills/launch-metrics/SKILL.md), [`message-house`](skills/message-house/SKILL.md), [`sales-value-narrative`](skills/sales-value-narrative/SKILL.md), [`buying-journey-enablement`](skills/buying-journey-enablement/SKILL.md)
- Also: [`LICENSING.md`](LICENSING.md), an [OpenCode install guide](docs/INSTALL-OPENCODE.md), and drift guards for prose counts
- Library now at **83 skills** · full story in the [release note](docs/announcements/2026-11-13-v0-85-lifecycle-bundles.md)

**v0.84 — August 10, 2026 · The Lifecycle & End-of-Life Suite**
- **7 new skills + 1 upgrade** for the part of product management nobody trains you on: what to do with a product that has stopped growing, and how to retire one without losing the customer
- Start upstream of the kill decision. [`lifecycle-play-advisor`](skills/lifecycle-play-advisor/SKILL.md) and [`product-lifecycle-plays`](skills/product-lifecycle-plays/SKILL.md) diagnose where a product actually sits using seven transition questions, then pick between the three plays — **extend, replace, or retire**. Includes the seven replacement hazards and a risk register whose contingency column asks the question everyone skips: *what is Plan B?*
- The EOL chain: [`eol-readiness-advisor`](skills/eol-readiness-advisor/SKILL.md) (go/no-go, and it will tell you to hold) → [`eol-stakeholder-sequence`](skills/eol-stakeholder-sequence/SKILL.md) (Legal before Finance before Sales — get the order wrong and you find the landmines after the announcement) → [`eol-checklist`](skills/eol-checklist/SKILL.md) (phase-gated, an owner on every item) → [`eol-internal-enablement`](skills/eol-internal-enablement/SKILL.md) (your teams ready *before* customers hear) → [`eol-message`](skills/eol-message/SKILL.md) (upgraded: three transition paths including the honest no-replacement case) → [`eol-process`](skills/eol-process/SKILL.md) (the whole thing, six phases, including the post-EOL review everybody skips)
- **Right-sizing is a dial you set, not a verdict handed to you.** Every skill offers Light / Standard / Heavy, defaults to Standard, and names what a lighter choice leaves uncovered. A feature deprecation should never get a flagship playbook — that's how teams learn to ignore EOL process on the sunset that actually matters
- **No tight coupling.** Every skill runs standalone; the workflow is a recommended route through independent stops, not a pipeline. Enter wherever you actually are — including mid-sunset, with a diagnostic that maps symptoms ("Support is drowning") to the phase that got skipped
- Library now at **77 skills** · full story in the [release note](docs/announcements/2026-08-10-v0-84-lifecycle-and-eol-suite.md)

**v0.83 — July 17, 2026 · The Market Intelligence Suite**
- **14 new skills + 2 major upgrades** — the biggest single addition in the library's history. Run competitive and market research like an intelligence agency instead of a term paper: eight collection disciplines (OSINT → MASINT), signal → inference chains, confidence stacking, and a fusion cadence
- New interaction mode: [`autonomous-investigation`](skills/autonomous-investigation/SKILL.md) — the protocol for research that proceeds *without* you. Question budgets, a search-plan gate, **Fact / Inference / Assumption** labels on every claim, do-not-invent lists, and stable diffable schemas, so investigations can run on a schedule and you can diff this quarter against last
- The investigation chain ([market-landscape-scan](skills/market-landscape-scan/SKILL.md) → [competitive-research-snapshot](skills/competitive-research-snapshot/SKILL.md) → [competitive-intel-watch](skills/competitive-intel-watch/SKILL.md) → [battle-card-builder](skills/battle-card-builder/SKILL.md)), evidence-cited strategy frameworks ([swot-analysis](skills/swot-analysis/SKILL.md), [porters-five-forces](skills/porters-five-forces/SKILL.md), [ansoff-matrix](skills/ansoff-matrix/SKILL.md)), monitors and miners ([voice-of-customer-miner](skills/voice-of-customer-miner/SKILL.md), [pricing-packaging-tracker](skills/pricing-packaging-tracker/SKILL.md), [pestel-delta-monitor](skills/pestel-delta-monitor/SKILL.md)), and the six-step umbrella [competitive-analysis-process](skills/competitive-analysis-process/SKILL.md)
- Upgraded: `tam-sam-som-calculator` (three entry modes, including autonomous bottom-up research) and `company-intel` (Executive Signal Refresh rerun pattern — Then/Now diffs and **Dropped Language**: what leaders *stop* saying is often the strongest signal)
- Library now at **70 skills** · full story in the [release note](docs/announcements/2026-07-17-v0-83-market-intelligence-suite.md)

**v0.82 — July 8, 2026**
- Added `incoming-request-advisor` (Interactive) — drop in a Slack ping, email, mandate, or escalation and get a structured breakdown that separates the literal ask from the real job-to-be-done, reads sender power and stake, and points you toward a reply. Ships with a copy/paste template so you can run it by hand too
- **New: a browsable [download shelf](dist/) at `/dist`** — no terminal, no Releases tab. Read the plain-language [README](dist/README.md), scan the [CATALOG](dist/CATALOG.md), and download any skill or pack straight from the repo. Built for PMs who just want the skills
- Library now at **56 skills**

**v0.81 — July 4, 2026**
- Every skill now has a required `## Input` section: what to bring, what happens to context you supply up front (it's used, not re-asked), and reassurance that arriving empty-handed is fine — the guided flow covers the rest
- Added `argument-hint` autocomplete for Claude Code users; deliberately **no** `$ARGUMENTS` templating — it breaks on every other runtime and teaches the reader nothing ([why](CONTRIBUTING.md))
- Validator now enforces the convention: skills fail without an Input section or with bare `$ARGUMENTS` in the body
- Streamlit playground shows each skill's "What to bring (all optional)" before you start a session
- Restored `agent-orchestration-advisor` (Interactive) — the multi-agent workflow design skill was referenced everywhere but only existed on an orphaned commit; recovered from git history and brought up to current standards

**v0.80 — June 19, 2026**
- Added `stakeholder-identification` (Component) — comprehensive stakeholder brainstorm using allies/audiences/influencers, R/P/D marking, equity lens, and bias check; narrows to priority targets
- Added `stakeholder-mapping` (Component) — two complementary grids (Power × Interest + Impact × Power); comparing outputs reveals who you're under-engaging relative to how much the product affects them
- Added `stakeholder-engagement-advisor` (Interactive) — per-stakeholder engagement planning via Adaptive Decision Ladder: three questions on profile, power/impact, and context deliver tailored message framing, medium, cadence, and a named next action

All three adapted from the [MITRE Innovation Toolkit](https://itk.mitre.org) via the companion repo [MITRE ITK Skills](https://github.com/deanpeters/MITRE-ITK-Skills) — worth a bookmark if you work in discovery, facilitation, or cross-functional product strategy.

**v0.79 — May 15, 2026**
- Added `organic-growth-advisor` — McKinsey Growth Pyramid triage for new segments, geographies, channels, or products
- Added `pm-skill-creator` — interactive skill for designing repo-compliant skills via guided conversation
- Fixed missing `.claude-plugin/plugin.json` that silently blocked Claude Code skill discovery
- Added configurable input length guard (`PM_MAX_INPUT`) and path traversal protection to helper scripts

→ [Full changelog](docs/CHANGELOG.md)

---

## Contributing

Found a gap? Have a PM framework worth formalizing? The bar is pedagogic — skills must teach the *why*, not just the *how*.

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines, or open an issue to start a conversation.

---

## License

[CC BY-NC-SA 4.0](LICENSE) — non-commercial use with share-alike.

**Everything in this repository — every skill, template, and doc — is licensed CC BY-NC-SA 4.0. There is no mix of licenses here.**

Some skills note in their Provenance sections that they were adapted from [product-manager-prompts](https://github.com/deanpeters/product-manager-prompts), Dean's earlier prompt library. That repo has the same author, so there is no license conflict: a license grants permissions to *other* people, and a copyright holder is free to adapt and relicense their own work. Those Provenance lines are lineage — a breadcrumb back to where an idea started — not a license dependency. No third-party MIT-licensed text is incorporated anywhere in this library.

**In plain terms:**

- ✅ **Use these skills in your day job** — at a for-profit company, with your team, in your agents. That's what they're for.
- ✅ **Adapt and remix them** — share what you build under this same license, with credit.
- ✅ **Teach with them** — workshops, brown bags, mentoring, sending the ladder down.
- ❌ **Don't sell them** — no repackaging the skills themselves into a paid product, course, or service without expressed written permission.
- 📄 **Need something citable for your legal team?** See [LICENSING.md](LICENSING.md): internal use at a for-profit company is fine, and what you produce *using* the skills is yours.
- 🤔 **Not sure your use qualifies?** [Open an issue](https://github.com/deanpeters/Product-Manager-Skills/issues) and ask. If you're using these in the spirit they were built — to get better at the craft and help others do the same — the answer is almost certainly yes.

The companion prompt library, [product-manager-prompts](https://github.com/deanpeters/product-manager-prompts), carries the same CC BY-NC-SA 4.0 license as of its v2.3.0, with its own plain-language permissions (stricter on commercial use) — see its [LICENSING.md](https://github.com/deanpeters/product-manager-prompts/blob/main/LICENSING.md), which governs that repo.

---

## Questions

- **GitHub Issues:** [Report bugs or suggest features](https://github.com/deanpeters/Product-Manager-Skills/issues)
- **LinkedIn:** [Dean Peters](https://linkedin.com/in/deanpeters)
- **Productside:** [AI PM consulting and training](https://productside.com)
