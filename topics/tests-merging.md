# Tests and merging at high speed

## What the best people do

- Test less before the merge and all of it after: [Tomas Vykruta](https://x.com/tvykruta/status/2135168877478736156), 2,508 changes in 8 weeks, at most 600 tests before the merge. A program opens a revert but does not merge it. [Codex](https://github.com/openai/codex/pull/16072) and [Anthropic](https://www.anthropic.com/research/redesigning-source-control) also moved the full run behind the merge.
- Use a green result again when nothing the test touches has changed: [a1ter_nate_irl](https://x.com/a1ter_nate_irl/status/2134072762167927002) went from 0.6 to 79.9 percent reused tests. [Stripe](https://stripe.dev/blog/selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-monorepo) records every file a test opens.
- Cut the time between steps: [Reason Machines](https://x.com/larstalian/status/2111181902950637653) went from 7.9 to 2.9 minutes in the middle and from 114 to 7.2 minutes for the slowest 5 percent, mostly by less coordination.
- Group by area and halve a red group: a1ter_nate_irl, with a replay of 966 changes. One bad change among unrelated ones cost 363 seconds.
- Limit open work: [Garry Tan](https://x.com/garrytan/status/2136219911873855935) (nobody starts new work above 10 finished changes) and [Patrick Bamber](https://x.com/WhatsABamber/status/2137551265055822268) (3 to 4 open changes, 295 to 22 minutes).
- Have fewer and better tests: [Fin](https://fin.ai/blog/should-you-rewrite-your-whole-test-suite) (run time down 73 percent, quality held or better in five of eight areas) and [Hudson Griffith](https://x.com/hudson_gri/status/2122410630649115054) (kept money, sign-in, secrets and user data).
- Repeat before you blame: [Google](https://hackthology.com/flake-aware-culprit-finding.html) found that about 40 percent of 13,600 red results had no guilty change, only a flaky test.

## Where they disagree

- Before or after the merge: [David Crawshaw](https://blog.exe.dev/replace-your-ci) wants everything before it, because the agent still knows why it made the change. Steve Yegge first ran a queue, gave it up and lets main go red under load.
- Queue or no queue: Ramp dropped theirs, Reason Machines built a better one, Paradigm says "push to master" and marks it as controversial.
- Undo by a program: Reason Machines and Tomas Vykruta leave the last word to a person. We let a program do it.
- Deleting tests: nykdotdev warns to write down the invariants first. Luke Parker called the own post an exaggeration a day later. Sherwood (shcallaway) deleted 800,000 lines of unit tests; we have not found a follow-up with results yet.
- Tests written by agents: [OpenCSG](https://arxiv.org/abs/2612.45715) found that of 14 implementations that passed all tests of their own authors, only one passed all hidden tests.

## What we do

- Ten tests before a release since 29 December 2026. A new one must replace one.
- One review for each change since 30 December 2026.
- Changes that do not touch payments merge after a short check, and the full run plays on main after it. A program undoes a guilty change. It once blamed the wrong one: the red was a slow case, not a fault. So the plan is to play a red again, on main and on the commit before, before anything is undone.
- Payment changes keep their checks before the merge.
- Started on 29 December, not finished: reuse by touched code, groups by area, one build for all jobs, a clock that the test moves.

## What we should try next

1. Count what the reuse of results misses, not only what it saves. When the base or the coverage cannot be proved, run everything and say so.
2. Measure how often the undo was right, and publish the number beside the number of undos.
3. Replay our own last month before the next change to the merge program.
4. Read each week what was repaired after a merge and turn repeats into checks.
