#!/usr/bin/env python3
"""Build the two rehearsal readouts as static HTML (prints to PDF). Quotes are verbatim from
runs/2026-12-06-sessions-opus/*/transcript.md, diary.md and teach-back.md."""
# Historical editorial content below is retained for audit, not reused as findings.
# This generator never read its claimed source records. Do not regenerate its readouts.
raise SystemExit("Retired historical readout generator: hardcoded findings are not verified evidence. Existing readouts preserved.")

import html, os, sys
OUT = sys.argv[1]
e = html.escape

JEFF = dict(
    name="Jeff Patton's Story Mapping plugin", start="started with <code>story-mapping-guide</code>", short="Jeff's plugin",
    began="Morgan's own morning", turns=8, conf_end="3 to 3.5",
    steps=[  # label, who (me/coach/both), confidence after this coach turn, feeling
        ("A primer, then a menu of four ways to start", "coach", 2, "curious, a bit overwhelmed"),
        ("“Just tell me what you do”: Morgan writes their morning", "me", 2, "engaged"),
        ("Coach groups the cards and spots a missing step: pack school bags", "both", 3, "curious, kind of into it"),
        ("Morgan corrects the coach; the story ends at the desk", "both", 3, "a bit impatient"),
        ("Morgan asks to slice: “you overslept, 40 minutes late”", "me", 3, "clicking, a little proud"),
        ("Morgan finds “the cheaper version of the same thing”", "both", 4, "relieved, kind of excited"),
        ("A cheat sheet, and a first look at the work project", "me", 4, "proud, relieved"),
    ],
    made=["Their whole morning, in their own words", "The end of the story: “I'm not done until I'm at my desk”",
          "Fixes to the coach's grouping (coffee, email)", "The late-morning slice, and the cheap versions: let the dog out back, lunch money, granola bars in the car",
          "An assumption to check on the work project"],
    left_with="A sliced map of their morning, a one-page cheat sheet, and a plan to use the morning as a warm-up with the team.",
    moments=[("“So is ‘let the dog out back’ the card for that column? Like a cheaper version of the same thing?”", "Morgan, discovering the idea the coach then named: “Don't cut the step. Thin it.”"),
             ("“Can we get to the slicing part? That's the part I really don't get.”", "Morgan, telling the coach the pace was off. The coach went straight there."),
             ("“Oh, the tech forgetting to tap ‘on my way’ is exactly the school bags problem.”", "Morgan, carrying a lesson from the morning to the work project. The coach raised the tech; Morgan made the link.")],
    teach="“The point isn't really the map. It's the conversation, because two people can read the same doc and picture totally different things.”",
    learn=["Let Morgan group the cards before the coach does. Telling an activity from a step was Morgan's first question and still their top worry at the end.",
           "Don't open with ideas you won't come back to. The garlic metaphor and the “evidence board” came up once and returned as an open question in the teach-back.",
           "Once two people are in the story (Morgan and the kids, the homeowner and the tech), show how to map both."],
    borrow="The oversleep exercise: a real constraint, a clear outcome (“kids at school on time, me at my desk, nobody in tears”), and “tell me which cards stay.” Morgan's own life did the teaching.",
)
SKILL = dict(
    name="Product Manager Skills: user-story-mapping", start="started with <code>user-story-mapping</code>", short="the user-story-mapping skill",
    began="a lesson, then Morgan's morning, then the work project", turns=9, conf_end="3",
    steps=[
        ("A full lesson with a takeout example", "coach", 2, "overwhelmed, a bit curious"),
        ("“Can we just try it?”: Morgan's morning", "both", 2, "engaged, a little unsure"),
        ("Morgan names the big chunks; coach shapes the backbone", "me", 3, "curious, slightly skeptical"),
        ("Coach sorts the cards and draws the lines (“lunch money” lands)", "both", 3, "clicking, a bit dependent"),
        ("Two sorting questions; Morgan sorts three new cards alone", "me", 3, "proud-ish"),
        ("Onto the work project: who are the users?", "me", 3, "curious, slightly exposed"),
        ("Morgan drafts the alerts backbone and spots a timing problem", "me", 4, "a-ha, little tired"),
        ("Framing it as a question for the manager", "me", 4, "relieved, proud"),
    ],
    made=["Their morning's big chunks and tasks", "Where the shower and email belong, and why", "Three cards sorted alone, including an edge case",
          "A first backbone for SMS arrival alerts, with ? marks", "The finding: the text may arrive after people already took the day off"],
    left_with="A morning map to use as a warm-up, a rough alerts backbone, a real product question for the manager, and two sorting questions on a sticky note.",
    moments=[("“You did most of the sorting there. I'm not sure I could've drawn the lines myself.”", "Morgan naming the dependence. The coach handed back two questions and three practice cards."),
             ("“It's not ‘do we do lunch or not,’ it's ‘what's the cheapest version of lunch.’”", "Where slicing clicked."),
             ("“So the alert might come too late to save the whole day?”", "Morgan's own finding on the real project, found by mapping the whole journey.")],
    teach="“Seeing the whole journey shows you things a feature list doesn't. For our alerts project, it showed me the text might arrive after people already decided to take the day off.”",
    learn=["Ask before explaining. Morgan's last line came back to it: “this was way more useful than the first wall of text.”",
           "Hand over the pen before the first sort, not after. Morgan wrote in the diary: “I watched them draw the lines, I didn't draw them.”",
           "Coach for what Morgan came for: leading next week's session. Every item on Morgan's help list was about running the room."],
    borrow="Two portable sorting questions: “does it break or just get worse?” and “is there a cheaper version?” Morgan wrote them on a sticky note and used them again, alone, in the teach-back.",
)
WORKSHOP = dict(
    name="Product Manager Skills: user-story-mapping-workshop", start="started with <code>user-story-mapping-workshop</code>", short="the workshop skill",
    began="Morgan's work project (SMS arrival alerts)", turns=7, conf_end="3",
    steps=[
        ("A primer, three ways to work, question 1 of 5", "coach", 2, "curious, a little overloaded"),
        ("Morgan picks a journey and names the feature", "both", 2.5, "engaged"),
        ("Morgan finds the real goal: “do I have to stay home?”; coach drafts the backbone", "coach", 2.5, "a bit passive"),
        ("Coach lists about 20 cards", "coach", 2.5, "overwhelmed, wanting control"),
        ("“Can I try the release lines myself?”", "me", 3, "proud, slightly nervous"),
        ("Morgan slices; the coach splits a card and draws the final map", "both", 3.5, "relieved, proud"),
    ],
    made=["The reframe: the homeowner's real question is whether to stay home", "The business goal, from Morgan's worry about the dispatchers",
          "A narrower scope: booking already works", "A new card: the tech came while I was out", "All three release slices, with reasons"],
    left_with="A complete story map of SMS arrival alerts in three releases, two open questions for the team, and a habit of splitting a card instead of arguing in or out.",
    moments=[("“So maybe that's the real journey?”", "Morgan, finding the homeowner's real goal without help. It framed the whole map."),
             ("“Can I try the release lines myself instead of you doing them? Otherwise I'll show up next week and only know how to read your map.”", "The turning point. Morgan asked for the work back, and confidence rose from there."),
             ("“I didn't know you could just cut a card in half instead of fighting about in or out.”", "What Morgan remembered most, from their own slice.")],
    teach="“It keeps you thinking about what the user is actually trying to do (for us, ‘do I have to stay home?’) instead of a list of features.”",
    learn=["Let Morgan draft the backbone first. Their draft (“get the text, read the text, wait”) was the best teaching material in the session, and building a backbone alone is what Morgan felt least able to do.",
           "Fewer cards and options per turn. Morgan, twice: “that's a lot”, “I skimmed it, sorry.”",
           "Keep the walking skeleton apart from release 1. The workshop taught them as the same thing (“Release 1 = the walking skeleton”, “usually your MVP”), and Morgan repeated it in the teach-back. Patton's book treats build order and releases as separate cuts."],
    borrow="One goal question to sort every card: “Does this stop a homeowner from calling dispatch?” Morgan carried it into a brand-new map unprompted: “does this matter for getting the older kid there?”",
)

CSS = """
/* VOICE everyday learning readout for designers and trainers
   IDEA a debrief wall after two coaching sessions
   PICTURE each session as a strip of sticky notes: colour = who did the thinking, number = learner confidence
   COLOUR whiteboard white, sticky yellow (learner), cool grey-blue (coach), split for both; marker blue notes
   TYPE Kalam for sticky notes and quotes + Source Sans 3 for reading
   LAYOUT finding first, the two strips full width, then what to borrow; details from page 2 */
:root{color-scheme:light dark;--bg:light-dark(#fff,#17191d);--ink:light-dark(#1d1f23,#eceae4);--soft:light-dark(#5b6067,#a9adb4);--line:light-dark(#e3e1dc,#33363c);--wall:light-dark(#f6f5f1,#202328);--me:#ffe46b;--coach:#cfdcec;--blue:light-dark(#1b5fd1,#7fb0ff);--note:#1d1f23}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Source Sans 3",system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(24px,3.5vw,48px) max(5vw,16px)}.wrap{max-width:1180px;margin:0 auto}
h1{font-size:clamp(30px,3.8vw,42px);line-height:1.08;letter-spacing:-.02em;margin:6px 0 10px;text-wrap:balance;max-width:30ch}
h2{font-size:22px;margin:0 0 10px}h3{font-size:17px;margin:0 0 4px}p{margin:0 0 10px;max-width:72ch}
.flag{display:inline-block;background:var(--me);color:var(--note);font-weight:600;padding:3px 10px;border-radius:3px;font-size:14px}
.lede{font-size:18px;color:var(--soft);max-width:72ch}
.strip{background:var(--wall);border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin-top:14px}
.shead{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 14px;margin-bottom:8px}.shead b{font-size:16px}.shead span{color:var(--soft);font-size:14px}
.row{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:7px}
.st{position:relative;font:14px/1.2 Kalam,"Comic Sans MS",cursive;color:var(--note);padding:7px 8px 26px;border-radius:2px;box-shadow:0 2px 0 rgba(0,0,0,.12);min-height:92px}
.st.me{background:var(--me)}.st.coach{background:var(--coach)}.st.both{background:linear-gradient(135deg,var(--me) 50%,var(--coach) 50%)}
.st .c{position:absolute;left:8px;bottom:5px;font:700 13px "Source Sans 3",sans-serif}.st .f{display:block;margin-top:6px;font-size:12px;opacity:.75;line-height:1.15}
.key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;color:var(--soft);margin-top:10px}.key i{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:5px;border-radius:2px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:16px;margin-top:6px}
.details .cols{grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))}
.card{background:var(--wall);border:1px solid var(--line);border-top:5px solid var(--me);border-radius:6px;padding:12px 15px}.card p{font-size:15px;margin-bottom:6px}
.q{font:17px/1.3 Kalam,cursive;margin:4px 0}.who{color:var(--blue);font-weight:600}
table{border-collapse:collapse;width:100%;font-size:14px;margin:6px 0 14px}th,td{border:1px solid var(--line);padding:5px 7px;vertical-align:top;text-align:left}th{background:var(--wall)}
ul{margin:0 0 10px;padding-left:20px}li{margin-bottom:4px}.small{font-size:14px;color:var(--soft)}.alt{background:var(--wall);border-top:1px solid var(--line)}
code{font-size:13px;overflow-wrap:anywhere}
.scroll{overflow-x:auto}.scroll .row{min-width:760px}
@media print{.band{padding:6px 0}.details{break-before:page}body{font-size:11px}h1{font-size:21px;margin:4px 0 4px;max-width:none}.lede{font-size:12px;margin-bottom:4px}.strip{padding:6px 8px;margin-top:6px}.shead b{font-size:12px}.shead span{font-size:10px}.st{min-height:58px;font-size:10.5px;padding:4px 5px 15px}.st .f{font-size:9px;margin-top:2px}.st .c{font-size:10px;bottom:2px}.key{font-size:10px;margin-top:4px}h2{font-size:14px;margin:8px 0 4px}h3{font-size:12px}.card{padding:6px 9px}.card p{font-size:10.5px;line-height:1.35}.flag{font-size:10px}p{font-size:11px}.cols{gap:8px}.band:first-of-type .cols{grid-template-columns:repeat(4,minmax(0,1fr))}code{font-size:9px}}
@page{size:Letter landscape;margin:.45in}
"""

def strip(c):
    notes = "".join(f'<div class="st {w}">{e(l)}<span class="c">{conf}/5</span><span class="f">{e(f)}</span></div>' for l, w, conf, f in c["steps"])
    return (f'<div class="strip"><div class="shead"><b>{e(c["name"])}</b><span>{c["start"]} · began with {e(c["began"])} · '
            f'{c["turns"]} learner turns · confidence afterward {e(c["conf_end"])}</span></div>'
            f'<div class="scroll"><div class="row" style="--n:{len(c["steps"])}">{notes}</div></div></div>')

def page(title, headline, lede, A, B, noticed, both_gap, fname):
    key = ('<div class="key"><span><i style="background:var(--me)"></i>Morgan doing the thinking</span>'
           '<span><i style="background:var(--coach)"></i>The coach doing it</span>'
           '<span><i style="background:linear-gradient(135deg,var(--me) 50%,var(--coach) 50%)"></i>Both</span>'
           '<span>Number: Morgan\'s confidence after that step, from their diary</span></div>')
    cards = "".join(f'<div class="card"><h3>{e(h)}</h3>{body}</div>' for h, body in noticed)
    def detail(c):
        rows = "".join(f"<tr><td>{e(l)}</td><td>{e(f)}</td><td>{conf}/5</td></tr>" for l, w, conf, f in c["steps"])
        mom = "".join(f'<p class="q">{e(q)}</p><p class="small">{e(why)}</p>' for q, why in c["moments"])
        return (f'<div><h2>{e(c["name"])}</h2><table><tr><th>What happened</th><th>How Morgan felt</th><th>Confidence</th></tr>{rows}</table>'
                f'<h3>What Morgan made with their own hands</h3><ul>{"".join(f"<li>{e(m)}</li>" for m in c["made"])}</ul>'
                f'<h3>What Morgan left with</h3><p>{e(c["left_with"])}</p>'
                f'<h3>Moments worth remembering</h3>{mom}'
                f'<h3>Teach-back: “What\'s a story map, and why bother?”</h3><p class="q">{e(c["teach"])}</p>'
                f'<h3>What this coach could learn</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in c["learn"])}</ul>'
                f'<h3>Worth borrowing</h3><p>{e(c["borrow"])}</p></div>')
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><link href="https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<section class="band"><div class="wrap">
<span class="flag">Rehearsal with an AI learner: shows how each coach behaves, not what people learn</span>
<h1>{e(headline)}</h1><p class="lede">{e(lede)}</p>
{strip(A)}{strip(B)}{key}
<h2 style="margin-top:22px">What we noticed</h2><div class="cols">{cards}</div>
<p style="margin-top:14px"><b>Neither coach</b> {e(both_gap)}</p>
</div></section>
<section class="band alt details"><div class="wrap"><div class="cols" style="gap:36px">{detail(A)}{detail(B)}</div></div></section>
<section class="band"><div class="wrap two"><h2>How we ran it, and how to read it</h2>
<p>Like a small usability test. One learner, “Morgan,” an associate PM three months into the job, with their own morning and a real work project (SMS arrival alerts at Fieldlight). Each coach started from its own front door, in Claude Code, on Claude Opus 5.5, with nothing else installed. Morgan said the same first words to each. Morgan kept a private diary after every turn, then did a teach-back: explain story mapping to a colleague, slice a new map alone, rate their confidence. An observer read each session afterward and wrote notes. No scores, no winner.</p>
<ul><li><b>Morgan was an AI.</b> It already knows story mapping, so this shows how each coach behaves, not what a person learns. The next step is the same session with real people: see <code>sessions/</code> in the testbed.</li>
<li>One session per coach. Run it again and the details will differ.</li>
<li>Learner card, session guide and observation sheet: <code>testbed/user-story-mapping/sessions/</code> in the Product Manager Skills repository. Raw transcripts stay with the person who ran them.</li></ul>
<p class="small">Run December 6, 2026. Jeff Patton's plugin v0.15.0, from mrjeffpatton.github.io/Story-Mapping-Plugin-Resources. Product Manager Skills by Dean Peters.</p>
</div></section></body></html>"""
    open(os.path.join(OUT, fname), "w").write(doc)

page("Morning Map Coaching Readout",
     "Both coaches got Morgan to the same idea: thin a step, don't cut it. Jeff's plugin let Morgan discover it; the skill took Morgan on to a real product question.",
     "Morgan, an associate PM who had never made a story map, asked two AI coaches for help before leading their team's first session. Here is each session, step by step.",
     JEFF, SKILL,
     [("Where they started", "<p>Both opened with more than Morgan could take in (“Okay, that's a lot” to both). Jeff's plugin offered a two-minute practice map, and Morgan picked it. The skill offered to work on a real product until Morgan asked: “Can we just try it?”</p>"),
      ("Who found the big idea", "<p>With Jeff's plugin, Morgan found it: “Like a cheaper version of the same thing?” With the skill, the coach drew the lines first, and Morgan noticed: “I watched them draw the lines, I didn't draw them.” The skill recovered well, with two sorting questions and three cards for Morgan to sort alone.</p>"),
      ("Where it led", "<p>Jeff's plugin led to a team warm-up and a cheat sheet. The skill went on to the work project, where Morgan found a real problem by mapping the whole journey: the text may arrive after people already decided to take the day off.</p>"),
      ("What each could borrow", "<p><span class='who'>The skill from Jeff's plugin:</span> the oversleep exercise, so the learner discovers the idea. <span class='who'>Jeff's plugin from the skill:</span> two portable sorting questions, and carrying the morning lesson into the learner's real work.</p>")],
     "practised what Morgan actually came for: leading the team's first session. Both teach-backs ended with the same worry: what to do when the room argues.",
     "2026-12-06-morning-map-plugin-vs-skill.html")

page("Workshop Coaching Readout",
     "Jeff's plugin built Morgan's confidence on their own morning. The workshop built a better map of Morgan's real feature, once Morgan asked for the pen.",
     "Same learner, same first words. Jeff's plugin started from Morgan's morning; the workshop skill went straight to Morgan's work project. Here is each session, step by step.",
     JEFF, WORKSHOP,
     [("Where they started", "<p>Jeff's plugin practised on something Morgan already knew. The workshop started on the real feature, offered three ways to work, and asked five questions, one at a time, with a recommendation each time.</p>"),
      ("Who did the thinking", "<p>With Jeff's plugin, Morgan wrote the morning's cards and the coach grouped them. With the workshop, the coach drafted the backbone and about 20 cards, and Morgan's confidence sat at 2.5 for three turns: “The coach basically wrote the whole map for me.” It rose only after Morgan asked: “Can I try the release lines myself?”</p>"),
      ("What Morgan left with", "<p>From Jeff's plugin: a sliced morning, a cheat sheet and a warm-up plan. From the workshop: a complete map of SMS arrival alerts in three releases, two open questions for the team, and the habit of splitting a card instead of arguing in or out.</p>"),
      ("What each could borrow", "<p><span class='who'>The workshop from Jeff's plugin:</span> start with something the learner knows, and let them draft before the coach does. <span class='who'>Jeff's plugin from the workshop:</span> one goal question to sort every card, and ending with a map of the learner's real work.</p>")],
     "practised running the room, which is what Morgan came for. And the workshop taught “release 1 = the walking skeleton = usually your MVP,” which Patton's book keeps apart.",
     "2026-12-06-workshop-plugin-vs-workshop.html")
print("ok")
