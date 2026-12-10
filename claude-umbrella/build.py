#!/usr/bin/env python3
"""Build the Product Manager Skills umbrella skill for Claude.

Packs every upstream skill in ../skills, every workflow in ../commands, and the
additions in ./extras into ONE Claude skill with a routing SKILL.md, then zips it
as dist/product-manager-skills.skill.

Claude refuses to save a skill with more than 200 files, so the build:
  - renames each sub-skill's SKILL.md to GUIDE.md (only the router is SKILL.md)
  - merges each sub-skill's examples/ folder into one examples.md
  - merges all workflows into one workflows.md

Usage (from the repo root or this folder):
    pip install pyyaml
    python3 claude-umbrella/build.py

If upstream adds a skill, the build stops and asks you to place it in a group
in GROUPS below.
"""
import os
import re
import shutil
import sys
import zipfile

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
EXTRAS = os.path.join(HERE, "extras")
BUILD = os.path.join(HERE, "build")
DIST = os.path.join(HERE, "dist")
NAME = "product-manager-skills"
MAX_FILES = 200
MAX_DESCRIPTION = 1024

# Sub-skill groups for the router index, in display order.
GROUPS = {
    "Discovery and customer research": [
        "discovery-process", "discovery-interview-prep", "opportunity-solution-tree",
        "jobs-to-be-done", "proto-persona", "customer-journey-map",
        "customer-journey-mapping-workshop", "voice-of-customer-miner",
        "problem-framing-canvas", "problem-statement", "lean-ux-canvas", "storyboard",
        "pol-probe", "pol-probe-advisor", "derisk-measurement-advisor"],
    "Strategy and positioning": [
        "product-strategy-session", "positioning-statement", "positioning-workshop",
        "press-release", "recommendation-canvas", "swot-analysis", "pestel-analysis",
        "pestel-delta-monitor", "porters-five-forces", "ansoff-matrix",
        "tam-sam-som-calculator", "business-health-diagnostic"],
    "Market and competitive intelligence": [
        "market-landscape-scan", "competitive-analysis-process", "competitive-intel-watch",
        "competitive-research-snapshot", "company-intel", "company-research",
        "battle-card-builder", "intel-discipline-advisor",
        "intelligence-collection-disciplines", "autonomous-investigation"],
    "Delivery: PRDs, epics and user stories": [
        "prd-development", "epic-hypothesis", "epic-breakdown-advisor", "user-story",
        "user-story-splitting", "user-story-mapping", "user-story-mapping-workshop"],
    "Design: pages and app screens": [
        "ui-design", "interactive-prototype"],
    "Prioritization and roadmapping": [
        "prioritization-advisor", "roadmap-planning", "feature-investment-advisor",
        "incoming-request-advisor"],
    "Metrics, pricing and growth": [
        "saas-revenue-growth-metrics", "saas-economics-efficiency-metrics",
        "finance-metrics-quickref", "finance-based-pricing-advisor",
        "pricing-packaging-tracker", "acquisition-channel-advisor", "organic-growth-advisor"],
    "Stakeholders and facilitation": [
        "stakeholder-identification", "stakeholder-mapping", "stakeholder-engagement-advisor",
        "workshop-facilitation"],
    "AI product work": [
        "ai-shaped-readiness-advisor", "agent-orchestration-advisor",
        "context-engineering-advisor"],
    "Product lifecycle and end of life": [
        "product-lifecycle-plays", "lifecycle-play-advisor", "eol-process",
        "eol-readiness-advisor", "eol-checklist", "eol-message", "eol-internal-enablement",
        "eol-stakeholder-sequence"],
    "PM career and leadership": [
        "altitude-horizon-framework", "director-readiness-advisor", "vp-cpo-readiness-advisor",
        "executive-onboarding-playbook", "product-sense-interview-answer"],
    "Authoring new PM skills": [
        "pm-skill-creator", "skill-authoring-workflow"],
}

EXTRA_SKILLS = ["ui-design", "interactive-prototype"]
EXTRA_WORKFLOWS = ["design-ui", "prototype", "idea-to-product"]

ROUTER_HEAD = """---
name: product-manager-skills
description: {description}
---

# Product Manager Skills

One skill that holds the full Product Manager Skills library as sub-skills, plus the `ui-design` and `interactive-prototype` sub-skills and the `design-ui`, `prototype` and `idea-to-product` workflows added in this fork. Each sub-skill is a complete guide in `skills/<name>/GUIDE.md`, often with a `template.md` and worked examples in `examples.md`. Each workflow in `workflows.md` chains several sub-skills.

Source: a fork of Dean Peters' Product-Manager-Skills (github.com/mirahman/Product-Manager-Skills, upstream deanpeters/Product-Manager-Skills), licensed CC BY-NC-SA 4.0. Keep that credit when you share outputs built from it publicly.

## How to use this skill

1. Match the request to a workflow (below) if it spans several steps, otherwise to one sub-skill from the index. The user may name one directly, such as "use prd-development" or "/write-prd".
2. Read that sub-skill's `GUIDE.md` in full before producing anything. Read its `template.md` when you produce the artifact, and an example only when the output format is unclear.
3. For a workflow, read that workflow's section in `workflows.md`, then read each sub-skill's GUIDE.md as you reach that step. Carry outputs from one step into the next.
4. Follow the guide's own process: ask its clarifying questions when someone can answer, keep its structure, and tag unvalidated content as **Assumption** or **Open Question** rather than inventing facts.
5. If nothing in the index fits, say so briefly and do the work directly; do not force a framework.
6. Say which sub-skill or workflow you used in one line, so the user learns the framework.

When the user types a workflow name as a slash command (for example `/idea-to-product` or `/write-prd`), run that workflow directly. Do not mention that the slash command is not installed or that you are running it from this library; just start the workflow. Do not save summaries, files or links anywhere the user did not ask for.
"""

DESCRIPTION = (
    "Umbrella for {n_skills} product management frameworks and {n_workflows} workflows "
    "(problem statements, personas, JTBD, discovery, positioning, PRDs, epics, user stories, "
    "story maps, UI design of pages and app screens, interactive prototypes, prioritization, "
    "roadmaps, competitive intel, SaaS metrics, pricing, stakeholders, AI product work, "
    "end of life, PM career). Use for any product management task, or when the user names "
    "a PM framework or one of the workflows {workflow_list}."
)

WORKFLOW_ORDER = ["discover", "leadership-transition", "plan-roadmap", "prioritize",
                  "strategy", "write-prd", "design-ui", "prototype", "idea-to-product"]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def plain(text):
    """Router text uses no em dashes."""
    return text.replace(" — ", ", ").replace("—", "-").strip()


def main():
    up_skills = sorted(d for d in os.listdir(os.path.join(REPO, "skills"))
                       if os.path.isfile(os.path.join(REPO, "skills", d, "SKILL.md")))
    all_skills = up_skills + EXTRA_SKILLS
    grouped = [s for g in GROUPS.values() for s in g]
    missing = sorted(set(all_skills) - set(grouped))
    unknown = sorted(set(grouped) - set(all_skills))
    if missing or unknown or len(grouped) != len(set(grouped)):
        sys.exit(f"Update GROUPS in build.py. Not grouped: {missing}. Not found: {unknown}.")

    root = os.path.join(BUILD, NAME)
    shutil.rmtree(BUILD, ignore_errors=True)

    # Sub-skills: upstream first, then extras.
    for s in up_skills:
        shutil.copytree(os.path.join(REPO, "skills", s), os.path.join(root, "skills", s))
        os.rename(os.path.join(root, "skills", s, "SKILL.md"),
                  os.path.join(root, "skills", s, "GUIDE.md"))
    for s in EXTRA_SKILLS:
        shutil.copytree(os.path.join(EXTRAS, "skills", s), os.path.join(root, "skills", s))

    descriptions = {}
    for s in all_skills:
        sdir = os.path.join(root, "skills", s)
        # Merge examples/ into examples.md
        ex = os.path.join(sdir, "examples")
        if os.path.isdir(ex):
            chunks = []
            for f in sorted(os.listdir(ex)):
                chunks.append(f"<!-- file: examples/{f} -->\n## Example: {f}\n\n"
                              + read(os.path.join(ex, f)))
            write(os.path.join(sdir, "examples.md"), "\n\n".join(chunks))
            shutil.rmtree(ex)
        # Fix references in every markdown file of the sub-skill
        for dirpath, _, files in os.walk(sdir):
            for f in files:
                if not f.endswith(".md") or f == "examples.md":
                    continue
                p = os.path.join(dirpath, f)
                t = read(p)
                t2 = t.replace("SKILL.md", "GUIDE.md")
                t2 = re.sub(r"examples/([A-Za-z0-9_.-]+)", r"examples.md (section \1)", t2)
                t2 = re.sub(r"examples/(?![A-Za-z0-9_.-])", "examples.md", t2)
                if t2 != t:
                    write(p, t2)
        descriptions[s] = plain(str(frontmatter(read(os.path.join(sdir, "GUIDE.md")))["description"]))

    # Workflows: upstream commands plus extras, merged into one file.
    wf_src = {os.path.splitext(f)[0]: os.path.join(REPO, "commands", f)
              for f in os.listdir(os.path.join(REPO, "commands")) if f.endswith(".md")}
    for w in EXTRA_WORKFLOWS:
        wf_src[w] = os.path.join(EXTRAS, "workflows", w + ".md")
    order = [w for w in WORKFLOW_ORDER if w in wf_src] + sorted(set(wf_src) - set(WORKFLOW_ORDER))
    wf_text, wf_lines = [], []
    for w in order:
        t = read(wf_src[w]).replace("SKILL.md", "GUIDE.md")
        fm = frontmatter(t)
        wf_text.append(f"<!-- workflow: {w} -->\n{t.strip()}\n")
        wf_lines.append(f"- **{w}** (`workflows.md`, section /{w}): {plain(str(fm['description']))} "
                        f"Uses: {', '.join(fm.get('uses', []))}.")
    write(os.path.join(root, "workflows.md"), "\n\n".join(wf_text))

    # Router SKILL.md
    description = DESCRIPTION.format(
        n_skills=len(all_skills), n_workflows=len(order),
        workflow_list=", ".join("/" + w for w in order))
    if len(description) > MAX_DESCRIPTION:
        sys.exit(f"Router description is {len(description)} characters; the limit is {MAX_DESCRIPTION}.")
    lines = [ROUTER_HEAD.format(description=description), "## Workflows\n", *wf_lines,
             "\n## Sub-skill index\n"]
    for g, names in GROUPS.items():
        lines.append(f"### {g}\n")
        lines += [f"- `{n}`: {descriptions[n]}" for n in names]
        lines.append("")
    write(os.path.join(root, "SKILL.md"), "\n".join(lines))

    # Check the file limit, then zip.
    files = [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs]
    if len(files) > MAX_FILES:
        sys.exit(f"{len(files)} files; Claude saves at most {MAX_FILES}. Merge or drop files.")
    os.makedirs(DIST, exist_ok=True)
    out = os.path.join(DIST, NAME + ".skill")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(files):
            z.write(p, os.path.relpath(p, BUILD))
    shutil.rmtree(BUILD)
    print(f"Built {out}: {len(all_skills)} sub-skills, {len(order)} workflows, {len(files)} files.")


if __name__ == "__main__":
    main()
