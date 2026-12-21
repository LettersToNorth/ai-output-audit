# The 12 Questions — AI Output Audit

> Take any AI output and walk down this list, one question at a time.
> **Any question you can't answer is a place it may be lying to you.**
>
> Marking: **［VERIFIED］** = traced to a complete real case; **［DRAFT］** = method comes from a published article, not yet written up as a standalone case.

---

### 01 · Does what it **says** match what it **did**? ［VERIFIED］

The task contract, the verdict, and the actual actions have to line up. What it reports is not evidence — what it changed is.

> Source: dsh-agent-teams plugin test (published 12/20).
> Key: the seven-field task contract plus `contractSnapshot` / `verdictStartSnapshot` exist precisely so that **claims and actions can be compared mechanically** instead of taken on faith.

---

### 02 · How many of my constraints did it actually follow? Check them one by one ［DRAFT］

Don't check whether it repeated your requirements back to you. Check each one against the output. If you can't say which constraint it dropped, assume it dropped it.

> Source: the five-part "where it fell short" breakdown.

---

### 03 · What did it **leave out**? Compare brief vs. delivery ［VERIFIED］

In the image-generation audit, the most useful step wasn't picking the best picture. It was putting two versions side by side and marking **what it didn't draw**.

> Source: AI image-generation audit (published 12/15).
> Key: failed outputs must be kept, because omission is often deliberate, not a capability limit.

---

### 04 · How much do I trust its own self-rating? ［DRAFT］

A model's score of its own work is a lead, not a conclusion.

---

### 05 · Does it still hold with a different seed? ［VERIFIED］

Same prompt, change one random seed. If the result changes, then what you were looking at was **this image**, not **this method**.

> Source: AI image-generation audit (published 12/15).
> Key: seed `705826919` → `705834838`. The face changed, even the direction of the eyelashes. Not one word of the prompt changed.

---

### 06 · If I break one line of code, will it notice? ［VERIFIED］

Don't listen to it say "I checked." Watch whether **its own tests can be killed**.

> Source: dsh-agent-teams plugin test (published 12/20) — mutation testing.
> Key: **mutant / killed / survived**. The number of survivors is your blind spot.
> A guard only fires if three conditions all hold: ① a mutant can be generated ② the test can observe the output ③ the mutant is actually injected into the path under test. Miss one, and the mutation score is a good-looking fake number.

---

### 07 · Have I actually costed it? All three layers ［DRAFT］

- **Setup layer**: how many tokens does the tool schema cost just to sit there?
- **Sync layer**: the overhead of shared context and retrieval
- **Review layer**: how long did the PR sit in the queue waiting for a reviewer?

> Source: "I hand-wrote a 40-line MCP client and measured what MCP actually costs" (scheduled 12/22).

---

### 08 · Did I reach this conclusion, or did it reach it for me? ［DRAFT］

If the conclusion came from it, your judgement didn't participate. But when it's wrong, the responsibility is still yours.

---

### 09 · How many of the facts it cited did I verify myself? ［DRAFT］

How many of those did you open the original source for?

---

### 10 · If it's wrong, how long until someone notices — and who? ［DRAFT］

> Source: the 8.1 million PR study (scheduled 12/26).
> Key numbers: agentic AI PRs wait P75 = 17.6 hours for review vs 3.4 hours for human-written — **5.25x slower**. But actual review time is only 1.5x slower (6.4h vs 4.2h).
> Conclusion: the bottleneck isn't "AI code is hard to review." **The queue is jammed.**

---

### 11 · Is the answer the same with a different model? ［DRAFT］

Run the same task across different models (GPT / Claude / Gemini / DeepSeek / GLM). One model's consistency is its style — it may also be its blind spot.

---

### 12 · Can I explain it to someone else? ［DRAFT］

If you can't explain it, you don't understand it. This isn't a rhetorical flourish — it's an acceptance criterion.

---

## Appendix: three layers of cost (generation is getting cheaper, verification isn't)

| Layer | What it is | Who pays |
|---|---|---|
| Setup | Tool schema sitting in every request | Every single call |
| Sync | Shared context, retrieval, handoffs | Once per extra agent |
| Review | PR queueing, waiting for review | Humans — and organizations |

> The difference between Elad Gil's **shards** and our **roles** is one word, and it's two different architectures.
> Shards isolate by task. Roles cut by identity — and the latter drags the communication cost of a human organisation back into the agent system.
