# AI Output Audit

> Everyone else teaches you how to prompt. This teaches you how to **audit** what comes back.

A reproducible method for checking AI output. Every question here comes from a case I actually ran — not from a blog post about best practices.

![The twelve questions](figs/ai-output-audit-12-questions.jpg)

---

## Why this exists

**Generation cost is falling. Verification cost isn't.**

Models ship every six weeks, so "knowledge about AI" depreciates in three months. But "how do you prove it actually did what you asked" does not depreciate.

Almost everyone is building stronger models. Very few are building **the way to prove the output is right**. That's the gap.

---

## How to use it

1. Take any AI output and walk down the 12 questions, one at a time
   - **English** → [`checklist.en.md`](./checklist.en.md)
   - **中文** → [`checklist.md`](./checklist.md)
2. **Any question you can't answer is a place it may be lying to you**
3. Every question links back to a specific case, so you can trace it

Plain Markdown. Nothing to install.

---

## Status

**v0.1 · 2026-12-20** · 4 of 12 verified against real cases; the other 8 are drafts (methodology from published articles, not yet written up as standalone cases).

| # | Question | Status |
|---|---|---|
| 01 | Does what it **says** match what it **did**? | Verified |
| 02 | How many of my constraints did it actually follow? | Draft |
| 03 | What did it **leave out**? (Compare brief vs. delivery) | Verified |
| 04 | How much do I trust its own self-rating? | Draft |
| 05 | Does it still hold with a different seed? | Verified |
| 06 | If I break one line of code, will it notice? | Verified |
| 07 | Have I actually costed it? (Setup / Sync / Review) | Draft |
| 08 | Did I reach this conclusion, or did it reach it for me? | Draft |
| 09 | How many of the facts it cited did I verify myself? | Draft |
| 10 | If it's wrong, how long until someone notices — and who? | Draft |
| 11 | Is the answer the same with a different model? | Draft |
| 12 | Can I explain it to someone else? | Draft |

### The 4 verified ones, with evidence

| # | Real case | Key evidence |
|---|---|---|
| 01 | dsh-agent-teams plugin test | Seven-field task contract + `contractSnapshot` / `verdictStartSnapshot`, so claims and actions can be compared mechanically |
| 03 | AI image-generation audit | Put the brief and the delivery side by side and mark what it **didn't** draw |
| 05 | AI image-generation audit | seed `705826919` → `705834838`: prompt unchanged, but the face and even the eyelash direction changed |
| 06 | dsh-agent-teams plugin test | Mutation testing: a reviewer broke two of the guard's three conditions, and **all 53 tests still passed** — green tests that test nothing |

Full citations are at the bottom of each entry in [`checklist.md`](./checklist.md).

---

## 中文版

每条清单背后的完整实测过程，写在公众号「硅基生命破壁人」（WeChat: 硅基生命破壁人）。

**已发文章（已验证条目的出处）**：

| 文章 | 对应清单条目 | 链接 |
|---|---|---|
| 《AI生图不是许愿，是验收》（12/15–16） | 03、05 | TODO：待补线上 permalink |
| 《我用 dsh 的团队插件，让 5 个 agent 组队开发，然后它们自己发现了自己写的 bug》（12/20） | 01、06 | TODO：待补线上 permalink |

**汇总长文（尚未发布）**：《我给 AI 输出做了十二道体检，附完整清单》

> **TODO** · 预计发布时间：**2027 Q1 末 / Q2 初**（依据 `2027-全球顶尖行动计划.md` §Q2「载体三件套」）。发布后回到本节补上链接。

> This repo's English content is self-contained — you do not need the Chinese original.

---

## Repo layout

```
README.md                       this file
checklist.en.md                 the 12 questions, English
checklist.md                    the 12 questions, 中文
figs/ai-output-audit-12-questions.jpg   shareable card (1200x1600)
build/render_checklist_card.py  regenerates the card (SVG -> JPEG)
LICENSE                         MIT
```

Regenerate the card:

```bash
python3 build/render_checklist_card.py
```

---

## License

MIT
