# Our own takeaways

State on 31 December 2026. **live** = in use. **started** = ordered or partly built. **decided** = chosen, not built. **not tried** = an idea. **dropped** = used and given up. "Live" does not mean "proved": where a number is missing, it says so.

| Date | Conclusion | State | From | What we know so far |
|---|---|---|---|---|
| 21 Nov 2026 | Agents write no unit tests. State and payments are checked by simulation. | live | [Paradigm, swarms](https://www.paradigm.xyz/writing/swarms) | Agents went around it: 325 saved rounds and 81 scenarios came in four days. A rule in text was not enough. |
| 25 Dec 2026 | Workers neither start tests nor watch them. | live | [yeemio](https://x.com/yeemio/status/2135611333500342656), own counts | On 29 December 27 percent of the builders' time still went into watching a test run. |
| 25 Dec 2026 | An agent ends while it waits, and a program wakes it. | started | [OpenAI](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/) | The wake works. The restart waits for a place: 307 of 340 hours in 636 cases. |
| 29 Dec 2026 | Changes that do not touch payments merge after a short check, all tests run on main after it, a program undoes a guilty change. | live | [Tomas Vykruta](https://x.com/tvykruta/status/2135168877478736156) | The undo once blamed the wrong change, so a red is now to be played again before anything is undone. |
| 29 Dec 2026 | Payment changes keep their checks before the merge. | live | [Hudson Griffith](https://x.com/hudson_gri/status/2122410630649115054) | |
| 29 Dec 2026 | Ten tests before a release. A new one must replace one. | live | Hudson Griffith, [Fin](https://fin.ai/blog/should-you-rewrite-your-whole-test-suite) | It was 59 steps and about 209 minutes of work. |
| 29 Dec 2026 | No real timers in tests. The test moves the clock. | started | Fin | |
| 29 Dec 2026 | A green result counts again when nothing the test touches has changed. | started | [a1ter_nate_irl](https://x.com/a1ter_nate_irl/status/2134072762167927002), Stripe | For the same source tree partly in use. |
| 29 Dec 2026 | Groups by area, halves when red, one build for all jobs. | started | a1ter_nate_irl | |
| 29 Dec 2026 | A pile of finished work stops new work. | changed later | [Garry Tan](https://x.com/garrytan/status/2136219911873855935) | Tried with a limit of 50 waiting changes. Fixed limits on tickets were taken back later. Fewer, wider tickets stayed. |
| 30 Dec 2026 | One review for each change. | live | [Arnav Sharma](https://x.com/arnavshr/status/2137549173893251148) | Before it were 2.3 on average, with little gain. |
| 30 Dec 2026 | A change that clashes is written again on the newest code, not repaired. | decided | our reading of [Liquid Software](https://www.paradigm.xyz/writing/liquid-software) | The essay does not say it. To be checked after 1, 2, 3 and 7 days. |
| 30 Dec 2026 | A rebuilt part runs beside the old one. Answers are compared before it serves anybody. | decided | Liquid Software, [Reason Machines](https://x.com/larstalian/status/2111181902950637653) | To be checked after 1, 2, 3 and 7 days. |
| 30 Dec 2026 | A killed job gets more time, and its passed parts are kept. | started | own counts, [Block](https://engineering.block.xyz/blog/the-missing-piece-for-local-ai-development) | About 250 jobs and 215 machine hours were lost in one week. |
| 31 Dec 2026 | Job classes on the test server: merging and releases first. Pushing out batch work is not built, almost none runs there. | started | [Google, Borg](https://research.google.com/pubs/archive/43438.pdf) | Trial from 31 December. It stays only when more jobs end in an hour. |
| 31 Dec 2026 | A target of 80 percent for the server, counted on processors and not on job places. | started | [Google on capacity](https://sre.google/static/pdf/login_winter20_10_torres.pdf) | Before it: 112 processors promised on 32 threads, 95 percent busy. The number 80 is ours. |
| 31 Dec 2026 | Many alarms at once get one step back: group by cause, small repair near the goal, rebuild far from it. | started | own practice, [Anthropic](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic) had three short-lived patches before a rebuild | 24 alarms became five causes. No result yet. |
| 31 Dec 2026 | Processor time comes from the system's own count, never from how long a job ran. | live | own mistake | We published 109 against 46 processor minutes. It was run time with waiting inside; a run shown as 113 minutes used 33. |
| Dec 2026 | Rewritten core parts in Rust get Kani proofs before they take over. | decided | [Kani](https://model-checking.github.io/kani/) | We say "proved" only together with the bounds. |
| Dec 2026 | Large merge groups made by hand. | dropped | [GitHub](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day/) had the same story | One bad change sank the group. About 1 group in 10 landed. |
| Dec 2026 | Whoever books a ticket chooses its priority. | dropped | own counts | Everything became urgent: 42 agents started by priority in one hour, none for the pile. |
| Dec 2026 | Alarms that only tell somebody. | to be replaced | own counts | In 310 of 373 cases nothing was started. An alarm that starts an agent works. |
| | Relay: a fresh agent after two failed repairs, with the best version only. | not tried | [Swarm Scaling Laws](https://www.paradigm.xyz/writing/swarm-scaling-laws) | Measured on one kind of task, not on product code. |
| | Seeds by level: few for a change, many at night. | not tried | [Oxia](https://github.com/oxia-db/oxia/pull/2183) | |
| | Replay a month of own history before the merge program changes. | not tried | Reason Machines | |

## Five sentences to keep

1. Most of the time goes into waiting between steps, not into the steps. Measure the gaps first.
2. A rule in text is forgotten. A type, a check or a program is not.
3. More agents help only until the slowest step is full.
4. Compare a new part with the old one on the same input before it takes over.
5. A number from a seller, a single day or a single project is a hint. Ours must be measured here.

Our own numbers on this page come from the prompts in [grok/](grok/) and from our own counts of 29 and 30 December 2026.
