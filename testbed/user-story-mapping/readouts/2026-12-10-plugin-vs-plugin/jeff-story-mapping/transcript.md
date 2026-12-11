# jeff-story-mapping: headless session

Started 2026-12-10T18:46:04. Finished 2026-12-10T18:49:58. Model claude-opus-5-5. Plugin dir: /private/tmp/claude-501/s/231879535742/scratchpad/sbs/src/jeff-repo/plugin. Turns: 8. Reached DONE: True

---

**PERSON**

Use the story-mapping-guide skill.

Hi, this is the "getting ready for work" story map from Jeff Patton's *User Story Mapping* book. I've read about story mapping, but slicing still hasn't clicked for me. Can you walk me through it with this map?

# User Story Map: Getting Ready for Work

Source: Jeff Patton, *User Story Mapping* (O'Reilly, 2014), chapter 5, "You Already Know How" (the backbone illustration). Transcribed and normalized by Dean Peters; some grouping is inferred.

This is a Now Map of a morning routine: how it's done today, not a software release plan.

## Activity backbone and user tasks

| Activity | User tasks (left to right) |
|---|---|
| Wake up | Stop alarm; Get out of bed |
| Get exercise | Dress for exercise; Exercise; Stretch or meditate |
| Check in with the outside world | Check communications; Check weather; Listen to news |
| Get cleaned up | Brush teeth; Shave; Wash; Apply deodorant; Take medication |
| Get dressed | Put on clothes; Gather pocket items |
| Commute to breakfast | Go downstairs |
| Make breakfast | Coordinate family; Prepare food; Eat breakfast |
| Do household chores | Wash dishes; Fold laundry; Clean kitchen |
| Spend quality time with family | Walk dog with spouse; Help daughter with homework |
| Prepare for work | Gather belongings; Say goodbye; Make coffee; Gather mail |
| Commute to work | Leave for work |

---

**COACH**

This uses the getting-ready-for-work map you pasted. Because it's a practice exercise, I won't create a story map file for it.

## First, one thing this map is missing

Your map has a **backbone**: the activities across the top and the steps under each one. Slicing doesn't happen in the backbone. It happens in the **body**, the cards stacked under each step that show different ways to do it: good enough, better, best.

> **You don't slice by choosing which steps to keep. You slice by choosing how well to do each step for a specific outcome.**

That's probably why slicing hasn't clicked yet. A map that has only a backbone has nothing to slice. So let's add the options. Patton uses this same morning to make the point: **what do you do when you oversleep?**

## Three mornings, three outcomes

Every slice starts with who it's for and what has to be true at the end. It doesn't start with features.

- **Slice 1: "I overslept."** I've lost 20 minutes. *Outcome:* I leave on time, clean enough, with my medication taken and my keys in my pocket, and nobody at home is in crisis. *How I'd know:* I'm out the door by 7:30 and don't have to run back in for anything.
- **Slice 2: "An ordinary Tuesday."** *Outcome:* I arrive feeling put together, and the house isn't a wreck.
- **Slice 3: "A great morning."** *Outcome:* I feel good, I've had time with my family, and I'm ready for a big day.

## The sliced map

The map is turned sideways here so it fits in a terminal. Read each column top to bottom as one whole morning.

| Activity → Step | Slice 1: Overslept | Slice 2: Ordinary day | Slice 3: Great morning |
|---|---|---|---|
| **Wake up** → Stop alarm, Get out of bed | Leap up | Get up | Wake before the alarm |
| **Get exercise** → Dress, Exercise, Stretch | — | 5-minute stretch | Run + meditate |
| **Check in** → Communications | Glance for "urgent" only | Skim email | Read properly |
| → Check weather | **Glance (decides coat/umbrella)** | Check | Check |
| → Listen to news | — | Headlines while dressing | Full podcast |
| **Get cleaned up** → Brush teeth | Yes | Yes | Yes |
| → Shave | — | Quick shave | Careful shave |
| → Wash | 2-minute rinse | Shower | Long shower |
| → Deodorant | **Yes. Non-negotiable.** | Yes | Yes |
| → Medication | **Yes. Non-negotiable.** | Yes | Yes |
| **Get dressed** → Clothes | Whatever's clean | Planned outfit | Ironed, chosen last night |
| → Pocket items | **Keys, wallet, phone** | Same | Same + earbuds, notebook |
| **Commute to breakfast** → Go downstairs | Run downstairs | Go downstairs | Go downstairs |
| **Make breakfast** → Coordinate family | "I'm late, you're on your own!" | Quick plan | Plan together |
| → Prepare food | Grab a banana | Toast or cereal | Cooked breakfast |
| → Eat | In the car | At the counter | At the table with family |
| **Chores** → Dishes, Laundry, Kitchen | — | Rinse dishes | All three |
| **Family time** → Walk dog, Homework | Ask spouse to walk the dog | 5 minutes on homework | Dog walk with spouse + homework |
| **Prepare for work** → Gather belongings | Bag + laptop | Same | Same, packed last night |
| → Say goodbye | Hug on the way out | Say goodbye | Proper goodbye |
| → Make coffee | Buy it on the way | Drip coffee | Pour-over |
| → Gather mail | — | — | Grab it |
| **Commute to work** → Leave | **Leave on time** | Leave | Leave early |

On a wall, each column would be a horizontal band of cards with a strip of tape between bands. Each step would have its banana, toast and cooked breakfast stacked under it. ([Here's what that looks like](https://cdn.jsdelivr.net/gh/mrjeffpatton/Story-Mapping-Plugin-Resources@main/inline-images/release-slices.webp).)

## What the slices teach

**1. Every slice runs from beginning to end.** Slice 1 isn't "wake up and get cleaned up, then do the rest later." That would leave you clean, in pajamas, at home. Each slice is a whole morning that gets you out the door, just a thinner one. A slice that stops partway through is a car without brakes.

> **Thin, not short.**

**2. The outcome decides what's in, not "importance."** Look at what survived Slice 1:
- **Check weather** stayed, while the news and email didn't, because it changes what you wear.
- **Deodorant and medication** are tiny cards, but leaving them out wrecks the outcome.

So the question isn't "what matters most?" It's "what does this person need to get this outcome?"

**3. Empty columns are allowed, but only on purpose.** Exercise and chores have nothing in Slice 1, and you can defend that, because the outcome doesn't need them. Family time is different. The dog still has to go out, so Slice 1 hands it to someone else, which is a workaround. In software, if a whole activity disappears from a release, ask whether these users can still finish their story without it.

**4. Fewer people makes a smaller slice.** Slice 1 is built around one person (me, late). Slice 3 serves spouse, daughter and dog too. One of the quickest ways to shrink a release is to narrow who it's for.

**5. You'll find holes while slicing.** "Make coffee" sits under *Prepare for work*, after breakfast. That's typical flow, not correct flow, but in Slice 1 it pushed coffee out of the house entirely. Slicing is often when a map's odd spots show up.

## The same moves in software

When you slice a real product map, ask these in order:
1. **Who** is this release for, and who is left out?
2. **What will they do**, and how will they benefit? That's the outcome.
3. **How will we know** it worked?
4. **Remove** everything they won't need for that outcome.
5. **Split and thin** what's left: the banana instead of the cooked breakfast.

The result is the **smallest successful release**, not just the smallest release. Slice 1 is small, but you still got to work.

## Try it yourself

Want to slice one? Pick one:
- **Snow day:** the office is closed, the kids are home, and you work from the kitchen table. What's the outcome, and what stays in?
- **Your own map:** we start a real story map for something you're working on. Slicing comes later, after framing it, the users, the backbone and the details.
- **Go deeper:** how a release slice differs from a *walking skeleton*, the thinnest build a team does first inside one release.

Which one?

---

**PERSON**

Wait, is the luxurious morning built on top of the rushed one? You called these release slices and stacked them in bands, so I'm not sure if Slice 3 adds to Slice 1 or is a separate morning. I'd rather skip the three options and stay with this map. Next I'd like to slice it for a luxurious morning.

---

**COACH**

## Slice 3 doesn't build on Slice 1

Each column in my table was a **separate morning**. You only live one morning at a time, so you'd never eat the banana and then also eat the cooked breakfast. Calling those columns "release slices" and drawing them as stacked bands was my mistake, and it's what made this confusing.

Horizontal slices on a map are used in two different ways:

| | What the bands mean | Do they add up? |
|---|---|---|
| **Slicing for an outcome** (what we're doing with this morning map) | Each band is one complete way to reach one outcome | **No.** Each band is its own whole story. |
| **Release slices** (a product map) | Each band is what ships in that release | **Yes.** Once Release 2 ships, people have Release 1 plus Release 2. A "better" card in R2 often *upgrades* an R1 card, for example a smarter search replacing a basic one. |

What stays the same in both: every band runs from beginning to end, and an outcome decides what goes in it.

So from here on we'll do one slice of this map, and it stands alone: **the luxurious morning**.

## Start with the outcome, not the cards

It's tempting to think a luxurious morning means keeping every card and choosing the best version of each. That isn't automatically true, which is why the outcome comes first. For example:
- If luxury means *nothing to do*, then **chores** and **check communications** might be the first things to go.
- If it means *time with the people I love*, then **family time** gets bigger and **exercise** might shrink.

Same map, two different luxurious slices.

**Question 1 of 3: What does "luxurious" mean for this morning? What has to be true when you walk out the door?**

Here's my suggestion to react to:

> *I leave feeling unhurried and cared for. I've moved my body, eaten well with my family, and nothing about work touched me before I left.*

You can:
- **Keep it**
- **Change it** (tell me what's different)
- **Write your own**

Once we agree on the outcome, the next two questions are what comes out of the slice and which version of each remaining step goes in.

---

**PERSON**

I'll keep your suggestion. I don't really know what my ideal version would be anyway, so let's go with it.

---

**COACH**

Good. The outcome for this slice is now:

> **I leave feeling unhurried and cared for. I've moved my body, eaten well with my family, and nothing about work touched me before I left.**

Not being sure what your ideal morning looks like is fine. The outcome gives us something to test each card against, and that's all slicing needs.

## Question 2 of 3: What comes out?

We go through every card and ask: **does this outcome need it?** Here's my suggestion. Each removal is tied to a part of the outcome:

| Out of the slice | Why |
|---|---|
| **Check communications** | "Nothing about work touched me." This is the first card to go. |
| **Listen to news** | The news is rarely unhurried. You'll hear it on the commute anyway. |
| **Gather mail** | It's mostly bills and to-dos. Leave it for the evening. |
| **Do household chores** (all three cards) | "Unhurried and cared for." On a luxurious morning, someone else does the dishes, or the dishes wait. |

**Everything else stays,** including **Check weather**, which is the only card left under *Check in with the outside world*. It's there because it helps you dress well, not because it's news.

A few things to notice:
- **A luxurious morning still drops cards.** It's not "everything, done the best way." It's whatever this outcome needs, and that can mean doing less.
- **A whole activity is gone.** *Do household chores* is empty, and that's deliberate: you can point to the words in the outcome that justify it.
- **The story still runs from end to end.** You still wake up, get clean, get dressed, eat, say goodbye and leave. We haven't cut a step the story depends on.

What would you like to do with these removals?
- **Keep them**
- **Change them:** put something back, or take more out
- **Ask why** about any one of them

After this, question 3 is the fun part: choosing the luxurious version of each card that's left.

---

**PERSON**

Keep them, that makes sense. Let's go to question 3.

---

**COACH**

## Question 3 of 3: Which version of each card?

For each card that's left, choose the version that serves the outcome. Here's my suggestion. The last column shows which part of the outcome each choice serves:

| Activity → Step | Luxurious version | Serves |
|---|---|---|
| **Wake up** → Stop alarm | Wake to a gentle light alarm, or no alarm at all | unhurried |
| → Get out of bed | Lie there for five minutes, then get up | unhurried |
| **Get exercise** → Dress for exercise | Clothes laid out | moved my body |
| → Exercise | 30-minute run or yoga | moved my body |
| → Stretch or meditate | 10 minutes of meditation | unhurried, cared for |
| **Check in** → Check weather | Quick glance to choose an outfit | — (plain) |
| **Get cleaned up** → Brush teeth | Brush teeth | — (plain) |
| → Shave | A careful shave, no nicks | cared for |
| → Wash | Long hot shower | cared for |
| → Deodorant, Medication | As usual | — (plain) |
| **Get dressed** → Put on clothes | An outfit you like, not just whatever's clean | cared for |
| → Gather pocket items | Keys, wallet, phone | — (plain) |
| **Commute to breakfast** → Go downstairs | Go downstairs | — (plain) |
| **Make breakfast** → Coordinate family | Everyone at the table at the same time | with my family |
| → Prepare food | A cooked breakfast, made together | eaten well, with my family |
| → Eat breakfast | At the table, phones away | with my family, no work |
| **Family time** → Walk dog with spouse | A long walk, not a quick lap | with my family, moved my body |
| → Help daughter with homework | Sit with her, no clock-watching | with my family |
| **Prepare for work** → Gather belongings | Bag ready by the door | — (plain) |
| → Make coffee | Pour-over, drunk sitting down | unhurried |
| → Say goodbye | A proper goodbye | cared for, with my family |
| **Commute to work** → Leave for work | Leave early | unhurried |

## What this step teaches

**Not every card gets the best version.** About a third of the cards are "plain." The outcome doesn't care how fancy your deodorant is, so we spend the luxury where the outcome lives and keep everything else good enough. In software it's the same: a release can have a polished checkout and a bare-bones settings page.

**Slicing finds overlaps.** *Walk dog with spouse* now counts toward "moved my body." You might not need a separate 30-minute run at all. A dog walk could cover exercise and family time at once, which would make the slice smaller and still meet the outcome.

**Slicing finds limits.** Add it all up and this morning takes about 2½ hours. Where does that time come from? Waking at 5:00? This is where the outcome runs into a budget. In software, the budget is a date or a team's capacity, and the same squeeze happens.

**Slicing can move the story's edges.** "Clothes laid out" and "bag ready by the door" only work if someone did them *the night before*, which is before this story begins. A luxurious morning might really start the evening before. Hitting a slice you can't deliver inside the story is a good sign the beginning or end of the story should move.

## Your call

What would you like to do with these versions?
- **Keep them as they are**
- **Let the dog walk be the exercise:** drop the run and keep the morning shorter
- **Change some:** tell me which
- **Talk about the time limit:** what would you cut to fit, say, 90 minutes?

---

**PERSON**

Keep them as they are. That makes sense. Now, what would the morning I leave for a two-week vacation look like?

---

**COACH**

The luxurious slice is done, with all its versions kept as they are.

## A different kind of slice

This one is more interesting than it looks. The last two slices only removed cards or chose versions of them. This morning will probably push against the edges of the map: it doesn't end with *Leave for work*, and the dog can't just get a long walk. That's what you learn from it, but we'll get there in order.

## Question 1 of 3: What's the outcome?

As before, we decide what has to be true when you walk out the door before we touch any cards. Here's my suggestion:

> *I leave for the airport on time with everything I need. The house is safe to leave alone for two weeks: nothing will rot, leak, or go hungry. Work knows I'm gone, so I can stop thinking about it.*

Compare that with the luxurious slice. The last sentence is the opposite. On a luxurious morning, work didn't touch me at all. Here, I deal with work deliberately, once, so it can't reach me for two weeks. Expect some cards we removed last time to come back because of that.

What would you like to do with this outcome?
- **Keep it**
- **Change it:** tell me what's different
- **Write your own**

---

**PERSON**

Keep it. I'm not sure about the travel details, like whether it's the airport, so you decide those.

---

**COACH**

I'll fill in the travel details. Change any of these if they don't match what you picture:
- **The whole family is going.** You, your spouse and your daughter.
- **The flight leaves at 11:30.** A taxi picks you up at 8:30, so there's no car sitting in a lot for two weeks.
- **The dog goes to a kennel** on the way to the airport.

Each choice changes the slice, which is the point: in software, too, a slice is only as clear as the details its outcome rests on.

## Question 2 of 3: In or out?

Same test as before: **does this outcome need this card?** The ↩ cards were out of the luxurious slice and are back in:

| Activity → Step | In or out | Why |
|---|---|---|
| **Wake up** → Stop alarm, Get out of bed | In | Missing this alarm costs you a flight. |
| **Get exercise** → all three | Out | There's no time, and you're about to have two weeks off. |
| **Check in** → Check communications | ↩ **In** | "Work knows I'm gone." You check one last time, then go quiet. |
| → Check weather | In | Check here and at your destination, plus the flight status. |
| → Listen to news | Out | |
| **Get cleaned up** → all five | In | Medication matters more than ever: you need two weeks of it. |
| **Get dressed** → Put on clothes | In | Comfortable clothes for travel. |
| → Gather pocket items | In | Now it includes **passports**. |
| **Commute to breakfast** → Go downstairs | In | |
| **Make breakfast** → Coordinate family | In | This is a bigger job than usual: three people have to be ready by 8:30. |
| → Prepare food, Eat | In | Use up what's in the fridge. |
| **Chores** → Wash dishes | ↩ **In** | "Nothing will rot." |
| → Fold laundry | Out | Packing happened last night. |
| → Clean kitchen | ↩ **In** | Same reason. Empty the fridge and take the trash out. |
| **Family time** → Walk dog with spouse | In | A short walk before the kennel. |
| → Help daughter with homework | Out | It's vacation. |
| **Prepare for work** → Gather belongings | In | This is now the luggage. |
| → Say goodbye | In | To the dog, at the kennel. |
| → Make coffee | In | A quick cup, or buy one at the airport. |
| → Gather mail | ↩ **In** | Mail piling up for two weeks tells people the house is empty. |
| **Commute to work** → Leave for work | **Out** | You're not going to work. |

## What this slice shows

**The same card, a different answer.** Chores were the first thing out of the luxurious morning. Here they're essential. Cards have no fixed priority; the outcome decides each time.

**The ending fell off.** *Leave for work* is out, and nothing on the map replaces it. *Prepare for work* is now the wrong name for that activity too. Every slice must run from beginning to end, and this one can't reach its end with the cards we have.

**The map has holes.** The outcome needs cards the map doesn't have: *pack suitcases*, *drop off the dog*, *set an out-of-office message*, *lock up and turn down the heat*, *leave for the airport*. You can only slice what's on the map. When an outcome needs cards that aren't there, you go back and add them before you can finish slicing.

What would you like to do with the in/out choices and travel details?
- **Keep them,** then we'll add the missing cards
- **Change something:** tell me what's different

---

**PERSON**

Keep them. Go ahead and add the missing cards.

---

**COACH**

## Where the new cards go

A missing card doesn't always mean a new step. First ask whether it fits **under a step the map already has**, as a detail. Only add a step, or a whole activity, when nothing fits.

| New card | Where it goes | What kind |
|---|---|---|
| Set out-of-office message | under **Check communications** | detail |
| Check passports and tickets | under **Gather pocket items** | detail |
| Pack two weeks of medication | under **Gather belongings** | detail |
| Empty fridge, take out trash | under **Clean kitchen** | detail |
| Ask a neighbor to collect the mail | under **Gather mail** | detail |
| Turn down the heat | **Secure the house** (new activity) | new step |
| Unplug appliances | **Secure the house** | new step |
| Lock up | **Secure the house** | new step |
| Drop off the dog | **Leave home** | new step |
| Ride to the airport | under **Leave home** → *Leave the house* | option |

Five of the ten cards fit under steps we already had. That's common: the backbone was mostly fine, and the details were what was missing.

## Two backbone names were too narrow

| Was | Now | Why |
|---|---|---|
| Prepare for work | **Prepare to leave** | It's the same activity, but the old name only told one story. |
| Commute to work → *Leave for work* | **Leave home** → *Leave the house* | The step stays general, and the options sit under it: *drive to work* on a workday, *ride to the airport* today. |

Renaming changes the backbone, so it touches every slice. Check the other three: the overslept, ordinary and luxurious mornings still read fine, because *Prepare to leave* and *Leave the house* tell their stories too. Good backbone names describe the goal, not one particular version of it.

## The vacation slice, from start to finish

1. **Wake up:** Stop alarm · Get out of bed
2. **Check in:** Check communications (*set out-of-office message*) · Check weather (*here, at the destination, flight status*)
3. **Get cleaned up:** Brush teeth · Shave · Wash · Deodorant · Medication
4. **Get dressed:** Put on clothes · Gather pocket items (*passports, tickets*)
5. **Commute to breakfast:** Go downstairs
6. **Make breakfast:** Coordinate family · Prepare food (*use up what's in the fridge*) · Eat
7. **Chores:** Wash dishes · Clean kitchen (*empty fridge, take out trash*)
8. **Family time:** Walk dog with spouse
9. **Prepare to leave:** Gather belongings (*luggage, two weeks of medication*) · Make coffee · Gather mail (*ask a neighbor to collect it*)
10. **Secure the house** *(new)*: Turn down the heat · Unplug appliances · Lock up
11. **Leave home:** Drop off the dog · Leave the house (*ride to the airport*)

It now reaches its ending again, and every part of the outcome is covered:
- **On time with everything:** the alarm, passports, luggage and the 8:30 taxi.
- **Nothing rots, leaks or goes hungry:** the kitchen chores, *Secure the house* and the kennel.
- **Work knows I'm gone:** the out-of-office message.

**One knock-on change:** in question 2 we kept *Say goodbye* for the dog. Now that *Drop off the dog* is its own step, the goodbye happens there, so I've taken *Say goodbye* out of this slice. That's what happens in real mapping: adding cards moves things you'd already decided.

## The lesson from this slice

> **Slicing checks the map. If an outcome can't be reached with the cards you have, the map was incomplete, not the slice.**

This is why mapping teams usually expand the map, adding details and options under each step, *before* they slice releases. A new outcome is one of the best ways to find what's missing.

What would you like to do with the new cards, the renames and moving *Say goodbye*?
- **Keep them all**
- **Change something:** tell me what
- **Look at all four slices side by side**

---

**PERSON**

Keep them all. Thanks, slicing finally makes sense now that I've seen the same map serve three different outcomes.

DONE

---

**COACH**

All kept. The vacation slice now has its new cards, the two renamed backbone steps, and *Say goodbye* moved to *Drop off the dog*. The *Make coffee* card still sits under *Prepare to leave*, as in the original map.

## What you worked through

You actually sliced the same map four ways. You built two of them yourself, the luxurious morning and the vacation morning, and those taught the most. Here are the main ideas, each tied to the moment it came up:

- **Outcome first, cards second.** Every slice began with "what has to be true when I walk out the door?"
- **Thin, not short.** Every slice runs from *Wake up* to *Leave home*.
- **Cards have no fixed priority.** Chores were the first thing cut from the luxurious morning and essential for the vacation.
- **Spend the "best" version where the outcome lives.** About a third of the luxurious cards stayed plain.
- **Outcome slices are separate stories; release slices add up.** Each morning stands alone. A product's Release 2 builds on Release 1.
- **Slicing checks the map.** The vacation outcome showed missing details, a missing activity, and backbone names that were too narrow.

> **Same map, different outcomes, different slices. The map holds the options; the outcome picks from them.**

Since this was practice, I didn't create a story map file. If you want to slice something real later, say "start a story map" and we'll begin by framing the idea. That's how you'd build up to a map worth slicing.

