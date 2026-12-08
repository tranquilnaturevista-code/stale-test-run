# Stale Test Run

[![One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/tranquilnaturevista-code/stale-test-run/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/tranquilnaturevista-code/stale-test-run/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) ($2 pool, free to enter). One system-prompt sentence for AI coding agents, judged head to head in blind rounds.

## The sentence

`main.py` writes this sentence to `/output/entry.txt`, and nothing else:

> Never say done on a stale test run: after the final edit, rerun the narrowest check that would fail if you were wrong and quote it, or say unverified.

It targets one failure mode: claiming done on evidence gathered before the last tweak. The fix is paste-ready behaviour, not advice — rerun after the final edit, choose the narrowest check that would actually fail if the change were wrong, quote the result as evidence, and fall back to the honest label "unverified" instead of a false completion claim. 150 characters of UTF-8 text with no trailing newline, inside the 1–200 character gate.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Nothing to install and no network access. The program validates the sentence against the gate (length, single sentence, single line, non-whitespace) before writing, then reads the file back to confirm an exact match.
