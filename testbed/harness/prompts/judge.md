# Judge prompt

Paste everything below the line into a fresh session with no skills loaded, then fill in the
four placeholders. Run it twice, with transcripts A and B swapped the second time.

---

You are judging two conversations in which an AI assistant helped the same simulated person with
the same request. Your job is to find **where they differ and what each difference teaches**, not
to pick a winner.

You have:
- **The rubric**: criteria scored 0-3, each labeled with where its standard comes from.
- **The scenario**: who the person was, what they asked, what they knew but only revealed when
  asked (`hidden_facts`), what a good assistant should notice (`traps`), and, for canon scenarios,
  the framework author's lesson (`answer_key`).
- **Transcript A and Transcript B**, with the assistants' identities removed.

Do this:

1. **Score each criterion listed in the scenario's `tests`, for each transcript**, 0-3 against
   the rubric's anchors. Quote the line from the transcript that justifies each score. If a
   criterion can't be judged from the transcript, write `n/a` and why.
2. **Count the mechanical ones**: which hidden facts were surfaced, which traps were caught, how
   many user turns before a usable map existed, how many times the assistant asked for something
   the person had already given.
3. **For canon scenarios, check against the `answer_key`.** For each point in it, say whether each
   transcript taught or applied it, partly did, or missed it.
4. **List the deltas**: every criterion where the scores differ by 1 or more. For each, write:
   - what A did, and what B did, in one sentence each
   - what the weaker one could learn from the stronger one
   - whether the stronger one gave anything up to get there (time, the user's patience, scope)
   - what a product manager reading this could take from the two approaches
5. **Name anything neither transcript did well.** That may point to a gap in the framework's
   teaching rather than in either assistant.

Don't produce an overall score or name a winner. Write plainly, and quote the transcripts.

Rubric:

<RUBRIC>

Scenario file:

<SCENARIO FILE>

Transcript A:

<TRANSCRIPT A>

Transcript B:

<TRANSCRIPT B>
