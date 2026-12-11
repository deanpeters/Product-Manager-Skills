<!-- DRAFT for Dean. Not linked from anywhere. Loosely follows (and lovingly parodies) the structure of
Jeff Patton's "I taught Claude to map my way, time will tell if I regret it" (Nov 30, 2026):
https://jpattonassociates.com/story-mapping-claude-plugin/
[TBD] markers need the plugin-vs-plugin side-by-side before this goes out. -->

# Jeff Patton taught Claude to map his way. I compared an apple to his orchard, so I planted one too.

## tl;dr

If you just want to try it, skip this whole thing:

```
/plugin marketplace add deanpeters/Product-Manager-Skills
/plugin install storymap@pm-skills
```

Then type `/storymap:user-story-mapping-workshop` and tell it what you're mapping. It hands you
the map as a picture, too. You'll need
Claude Code. You'll also need a sense of humor, but that's true of most of my work.

And go read [Jeff's article](https://jpattonassociates.com/story-mapping-claude-plugin/) first.
It's better than this one, and he wrote the book. Literally.

## Do as Jeff says, not as I did

On November 30, Jeff Patton released a story mapping plugin for Claude and wrote about it. He was
kind enough to mention my library. He suspected he'd "duplicated a whole bunch of Dean Peters
product management skills," and in his appendix he said my workshop skill was "closer to how I'd do
it than I'd like to admit."

I'm going to be dining out on that sentence for a while.

Then he offered extra credit to anyone who could tell him what I'd done better. And I, being a
product manager with an AI agent and no supervision, immediately set out to answer that.

Here's how that went.

### What I really should have done…

#### Take a good hard look at all the other story mapping plugins

Jeff admits he only glanced at the other skills before building his. I did the opposite. I looked
so hard I compared the wrong thing.

Jeff built a plugin of 16 skills organized around one activity: story mapping. My AI agents (yes,
plural, I had Claude *and* Codex on it, because if you're going to make a mistake you should make it
with redundancy) compared his whole plugin against *one* of my skills. Then against my workshop
skill. Four fresh sessions, very rigorous, extremely wrong.

That's not a comparison. That's holding up an apple next to an orchard and announcing the apple is
"more focused."

#### Actually follow the process I preach

Jeff should have story-mapped his own plugin before building it. I should have done what I tell
every PM I coach: compare like to like, and judge a thing by the job it does for a person.

The unit of comparison is the activity, not the file. Jeff's plugin is a connected package. Mine
was a pile of good skills sitting on a shelf, waiting for someone to know which ones go together.
Those are different things to hand a PM. And my first evaluations scored outputs against a rubric,
which is how a programmer tests a function, not how a designer judges a coach. Story mapping is
about shared understanding between people. A rubric can't tell you whether a team understood
each other. Jeff makes this exact point in his article. I should have read it twice.

#### Really build an MVP

Jeff confesses his plugin is too big to be an MVP. Mine also has 16 skills.

MVP, my foot.

### What I did do, once I stopped digging

I built the orchard. It's called `storymap`, it's an installable plugin, and it walks story mapping
as one activity. It landed at 16 skills.

I swear I didn't count his.

## What I did, maybe different from Jeff…

### Small tools, chained together

I'm a Unix person at heart. The Unix philosophy says: write programs that do one thing well, and
make them work together. `ls` lists. `grep` finds. Pipe them and you get something neither could do
alone.

That's how the library works. Every skill does one thing and runs on its own. The plugin is the
pipe: a workshop skill that walks the activity (frame, empathize, open up, position, map and
split, envision, surface assumptions, stories, roadmap) and offers each skill as a stop *when the
session needs it*. You don't have to visit every stop. Which brings me to…

### There's more to a map than the map, so I gave the stuff around it its own skills

Jeff says the map is only part of it, and he's right. Where we differ is mostly packaging. He
built product thinking into his plugin. I already had most of it in the library, so the plugin
borrows from the shelf: problem statements, proto-personas, jobs to be done, opportunity solution
trees, storyboards, assumption mapping.

Two things were missing, so I built them:

- **A competitive matrix.** Benefit on one axis, true differentiation on the other, plotted
  against every real alternative. And the alternative that beats you usually isn't a competitor.
  It's doing nothing. It's doing it by hand. It's hiring somebody. It's the spreadsheet Mikey wrote
  in 2015 with a macro that nobody understands but everyone is afraid to turn off. And now, it's
  somebody in IT rolling their own AI over a long weekend.
- **A Now / Next / Later roadmap.** Outcome-based, after Janna Bastow and Todd Lombardo. A business
  outcome at the top, product outcomes laddering up to it, epics laddering up to those.

### Boulders, rocks, and stones

Here's the picture I use when I teach this. An activity is a boulder. Hit it with a hammer and it
breaks into one to four big rocks: the steps, which in software are basically epics. Hit each
rock again and you get one to four small stones: the tasks, which are usually your user stories.

The hammer has a name: Richard Lawrence and Peter Green's story splitting patterns. They work on
both swings, because an epic and a story are the same kind of thing at different sizes.

If a boulder breaks into seven rocks, you don't have a big boulder. You have two boulders.

### Stories in the lanes, epics on the roadmap

The map slices into Now, Next, and Later, and the lanes hold user stories. That's the level of
detail the engineering team needs. The roadmap rolls it up: the steps above those stories become
the epics in the release plan, and they ladder up to the outcomes. It's one ladder, read at two
heights, by two audiences.

### It draws pictures now

Jeff's plugin visualizes everything, and when I saw that, I'll admit I was jealous. A story map is
a wall of sticky notes. A markdown table of a story map is a spreadsheet wearing a costume.

So as of this release, mine draws too. Three skills now hand you a page as well as the text:

- **The story map:** boulders and rocks across the top, Now / Next / Later lanes of user stories
  underneath, and empty cells left visible so you can see what each slice skips on purpose
- **The opportunity solution tree:** the outcome on top, opportunities in the customer's words,
  solutions under each, and the one you picked with its experiment hanging off it
- **The Now / Next / Later roadmap:** the business outcome up top, three confidence columns, the
  release plan of time-boxed epics under a dotted line, and a capacity bar showing the room you
  left for walk-ins

They tell one story, too: the tree picks the solution, the map breaks it into stories, the roadmap
rolls the stories back up into epics and outcomes.

Each one is a single HTML file. No scripts, nothing pulled from the web. It opens offline, it
prints landscape, and you can email it to the VP who won't install anything.

[Screenshots: the three Fieldlight dispatch examples]

### I don't follow Jeff religiously, either

I love Jeff's book. I also steal from other people, because that's what practitioners do.

**My slices come from Janna Bastow.** Jeff slices a map by outcome, and so do I. But the three
lanes I draw, Now, Next, and Later, are borrowed from Janna's Now / Next / Later roadmap. Using
the same three words on the map and the roadmap means the engineers and the executives are finally
arguing about the same thing.

**My epics come from Shape Up.** Deep in my heart, I'm a Basecamp guy. Ryan Singer's *Shape Up*
taught me fixed time, variable scope. So every epic gets a tight time box: **one, two, or four
weeks**. And that box is how long we have to *finish the epic*, not how long we wait to see if the
feature worked. It caps the user stories that fit inside. When the time's up, the epic's done.
That's how you avoid the epic that never ends. You know the one. It's been "almost done" since
March.

Those little boxes stack. A four and a two, or three twos, shape a **six-week bet**. And six-week
bets slip quietly inside a Program Increment, which keeps the hyperscrumdamentalists happy. They
get their PI. I get my bets. Everybody gets their ceremonies.

## Why it'll bug you, because it bugs me too…

### It'll walk you through the whole workflow

Yes. It's annoying. I know. Jeff's does it too, and he apologizes for it, and now I'm apologizing
for mine. Solidarity.

But some people want the whole workflow. If you're new to this, or your team keeps building the
right thing for the wrong problem, the walk is the point.

And if you just want a map? We're granular. `user-story-mapping` is a standalone skill. Install
that one skill and it maps, and nothing else. That's the Unix thing again. Nobody makes you install
the whole operating system to use `cat`.

### It'll ask what your customers use instead

Every opportunity gets positioned. That means the plugin will, at some point, gently ask whether
your brilliant new feature actually beats Mikey's spreadsheet. Sometimes it won't. Better to find
that out from a plugin than from a renewal call.

### It'll make you leave room

The roadmap only lets you plan 50 to 60 percent of the team's capacity for outcome work. The rest
is for walk-ins, orphan epics, and keeping the lights on. Your VP will hate this. Your VP has also
never seen a quarter go to plan, so.

### It'll keep testing your confidence

Jeff's keeps asking how sure you are. So does mine, and it's a little obsessive about it. Every
claim gets a label: **Fact** (someone saw it), **Inference** (we worked it out from facts), or
**Assumption** (we're guessing, and we'll say so). The roadmap won't let you put something in Now
unless you're more than 80% sure, and Later only gets experiments. If you came for a confident
plan, it'll hand you an honest one instead.

### It'll speak in my voice

Jeff warns that his speaks in his voice. Mine speaks in mine, which is a pedagogue's voice. It
explains *why*. Every skill in the library tries to leave you knowing more than when you started,
so you can pass it on. I call that sending the ladder down. You'll call it "wordy." We're both right.

## You should still try it and let me know!

### There are lots of cool things it does

- **It draws.** The story map, the opportunity solution tree, and the roadmap, as pages you can
  print (more on that above)
- **It positions.** Every opportunity gets checked against the real alternatives, Mikey's
  spreadsheet included
- **It splits like a pro.** Lawrence's patterns, named as it uses them, so you learn the moves

### It'll comfortably ask you lots of questions

One at a time, with numbered choices and a recommendation, so you're never staring at a blank
box. And it shows its work: before building anything, it reads back what it knows, what it's
assuming, what's missing, and what conflicts. You correct it once, and it tells you what that
changed.

### It'll start from where you are

Paste in a pile of notes, a half-finished map, or nothing at all. It uses what you gave it and only
asks about what's actually missing. Show up with a whole map, like Jeff's morning, and it skips
straight to slicing. And it knows where to stop: map your morning routine and it won't turn your
shower into epics. Everyday maps stop at the map.

### It'll visualize everything and give you a cool take-home

Jeff's makes you a PDF. Mine makes you HTML pages: the map, the tree, and the roadmap, each one a
single file that opens offline and prints. It even made one when the session was "just practice."
Different format, same instinct: people need something to put on the wall.

## Extra credit: what did Dean do better?

Jeff asked. Here's my homework, and it's not the answer he might expect.

So this time I did it right. Plugin against plugin, orchard against orchard. Same model, two fresh
sessions, nothing else loaded. Both got Jeff's own morning map from chapter 5 of his book, and the
same three asks, one at a time: I overslept; give me a luxurious morning; what about the morning I
leave for a two-week vacation?

A caveat before anyone tweets anything: I had Claude play the person, one session each. That tells
you how the plugins *behave*. It doesn't tell you what a human *learns*. That part needs real
people, and it's next.

Both plugins got the big lesson right. The three mornings are alternatives on one backbone, not
releases stacked on each other. Both noticed the vacation morning didn't fit the map. Both said
so out loud. That's the part I'd have bet on.

The differences are where it got interesting. No winner. This isn't about whose plugin is better.
It's about what *you* can take from each, so you can build your own practice. That's the whole
point of a side-by-side: lessons in the deltas, for everyone.

### What you can learn from Jeff

His coach opened with a line I wish I'd written: *you don't slice by choosing which steps to keep;
you slice by choosing how well to do each step.* Leap out of bed, get up, or wake before the alarm.
Good enough, better, best, stacked under each step. My skills teach "above or below the line," and
they mention tasks changing shape, but they never name *versions of a step* as the thing you slice.
That's a gap, and I'm closing it. The rest of what I'm stealing, with gratitude, and what you should
steal too:

- **Thin, not short.** Every slice runs from the beginning of the story to the end. Otherwise
  you're clean, in your pajamas, at home
- **Fewer people, smaller slice.** The overslept morning is for one person. The luxurious one
  serves a spouse, a daughter, and a dog
- **Spend "best" where the outcome lives.** A luxurious morning doesn't need luxurious deodorant
- **When the map doesn't fit, fix the names first.** "Prepare for work" became "Prepare to leave."
  Mine bolted on a new column. His was the better habit

### What you can learn from Dean

Offered the same way, as things worth trying in your own practice, not as points scored:

- **Make the empty columns say what they cost.** Rushing costs you exercise. The luxurious morning
  gives up chores. An empty column isn't a gap; it's a trade-off you can point at
- **Write the assumptions under each slice.** "Rests on: dog sitter arranged, mail hold placed."
  When nobody knows, label it instead of making it up
- **Find the core.** The tasks that survive every morning (teeth, medication, clothes, keys) are
  the routine's real core, and in software, the seed of your thinnest slice
- **Say the ripples out loud.** When a later decision changes an earlier one, show before and
  after instead of quietly rewriting the map
- **Hand people something to keep.** Even a practice run ended with a page you can print and put on
  the wall

### What neither of us did (yet)

Patton's book fills the map with variations: no hot water, working from
home. Neither plugin asked. Both proposed the slices and let the person nod along. A real person
would push back, and that's where the real learning is.

Which brings me to the real lesson for anyone reading. Don't pick a plugin and outsource your
judgment to it. Run both. Notice where they differ. Keep what fits how you work, and teach it to
the next person. That's how you build your own greatness of practice.

So, Jeff: extra credit submitted. I think we both did some things better. I'm stealing four of
yours. Take any of mine you like.

[Screenshot: the storymap plugin's three-morning map]

## So, just install it and tell me how it goes

Like Jeff's, this is a release to learn. Both plugins are free, both are built by people who've
spent years teaching this stuff in rooms full of sticky notes, and both are going to be wrong in
ways neither of us can see yet. Try them both. Tell us what you find.

Have fun, and tell me how it goes.

## The Appendix: things you should try before, alongside, or instead of mine

- **Jeff Patton's story mapping plugin.** My take: start here. He wrote the book, and the plugin
  is the book, with opinions, in a terminal. https://mrjeffpatton.github.io/Story-Mapping-Plugin-Resources/
- **Jeff Patton, *User Story Mapping* (2014).** My take: if you've got the plugin but not the book,
  you've got it backwards.
- **`storymap`** (Dean Peters, Product-Manager-Skills). My take: the orchard. Install it when you
  want the whole walk. `/plugin install storymap@pm-skills`
- **`user-story-mapping`.** My take: the apple. Install it alone when you just want a map.
- **`user-story-mapping-workshop`.** Jeff's take, not mine: "closer to how I'd do it than I'd like
  to admit." I changed it on December 10, partly because of his article, so his take is now about a
  previous version. Tell him it's even closer.
- **`opportunity-solution-tree`.** My take: the step everyone skips. Three ways to solve it before
  you fall in love with one.
- **`competitive-matrix`.** My take: the one that makes you meet Mikey's spreadsheet.
- **`user-story-splitting`.** My take: the hammer, with all the patterns named.
- **`now-next-later-roadmap`.** My take: where the map goes to meet the executives.
- **Teresa Torres, *Continuous Discovery Habits* (2021).** My take: where opportunity solution trees
  come from. Read it before you draw one.
- **Richard Lawrence & Peter Green, *The Humanizing Work Guide to Splitting User Stories*.** My
  take: the hammer's owner's manual.
- **Janna Bastow (ProdPad) on Now / Next / Later roadmaps.** My take: the three words that finally
  let engineers and executives argue about the same thing.
- **Ryan Singer, *Shape Up* (Basecamp, 2019).** My take: fixed time, variable scope. The reason my
  epics are 1, 2, or 4 weeks and never "until it's done."
- **C. Todd Lombardo et al., *Product Roadmaps Relaunched* (2017).** My take: outcome roadmaps,
  explained to the people who still want dates.
