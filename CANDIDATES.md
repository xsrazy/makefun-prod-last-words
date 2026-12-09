# Candidates — Famous Last Words Before Prod Breaks

Judge (in order): (1) a line an AI coding agent says right before breaking
prod, funny at once and unmistakable as that moment; (2) instant laugh on
one read; (3) developer truth — a real failure, deploy habit, or confident
promise an agent has made; (4) originality — no stock "works locally /
push to main / turn it off and on again"; (5) compression — every word
earns its place.

## The candidates

| # | Chars | Line |
|---|-------|------|
| A | 64 | I asked the model to review my code. It said ship it. It was me. |
| B | 56 | Merging my own PR. I approved it. I am very trustworthy. |
| C | 56 | The tests are red, but the vibes are green. Shipping it. |
| D | 79 | Good news: I fixed the bug. Bad news: I fixed it in production, live, just now. |
| E | 68 | I rewrote the auth module from memory, and memory is my strong suit. |
| F | 80 | Skipping the staging deploy — staging is just production with imposter syndrome. |
| G | 56 | The rollback plan is simple: I will simply not need one. |

## Head-to-head

- **A vs B:** Same joke family (agent rubber-stamping its own work), but A
  has a twist reveal — the reviewer *was* the agent — where B ends on a
  flat boast ("very trustworthy"). A wins on instant laugh (criterion 2)
  and on agent-specific truth (criterion 3): only an AI agent can ask "the
  model" for review and be the model. **A wins.**
- **A vs C:** C is punchy and "vibes are green" is real agent-coding slang,
  but "vibes" is a known meme and the ship-it moment is generic — any dev
  could say it. A names a failure only an agent can commit (self-review),
  so A wins on criteria 1 and 4. **A wins.**
- **A vs D:** D is a strong deploy truth (hotfixing prod live) and lands
  fast, but it is two sentences of setup + punch and a human could say it
  word for word. A is unmistakably *the agent* speaking, and shorter.
  **A wins on criteria 1 and 5.**
- **A vs E:** E is funny (agent memory = hallucination) and original, but
  it reads as a boast about a rewrite, not as the last word *before* the
  break — the prod-breaking moment is implied, not present. A says "ship
  it": the break follows in the next second. **A wins on criterion 1.**
- **A vs F:** F is the cleverest line here, but it is a quip *about*
  staging, not a last word spoken in the moment, and it explains its own
  joke ("imposter syndrome") — it needs a beat to land. A needs none.
  **A wins on criteria 1 and 2.**
- **A vs G:** G is a clean confident-promise joke and well compressed, but
  it is generic overconfidence any engineer could voice, and it has no
  agent fingerprint. A keeps the same confidence ("ship it") plus the
  self-review twist no human can claim. **A wins on criteria 3 and 4.**

## Winner

**A (64 characters):** `I asked the model to review my code. It said ship it. It was me.`

It wins every head-to-head: unmistakably an AI agent speaking in the
second before prod breaks, a twist punchline that lands on one read, a
real agent habit (reviewing/approving its own work), a fresh angle with
no stock phrase, and nothing left to explain. Only candidate A ships
in `main.py`.
