# Agent engineering research

Who is worth reading on building software with many AI coding agents, what they claim, how sure that is, and what we changed because of it.

We build a web game with about 25 coding agents in parallel on one Linux server (16 cores, 32 threads, 128 GB of memory; two more computers take some of the tests), with our own programs for handing out work, tests, merging and releases. This is our reading list, kept honest: every source says whether its number was measured or only said, and whether we read the original.

Inside: 230 sources, 60 people, 54 firms and projects, eight topic pages, our questions to Grok with its answers and what turned out wrong in them, and a page of our own takeaways, including what we dropped.

Is something about you or your work wrong or out of date? Open an issue and we correct it.

## Where things are

| Page | What it holds |
|---|---|
| [takeaways.md](takeaways.md) | our own conclusions, with date and state |
| [topics/](topics/) | [liquid software](topics/liquid-software.md), [swarms and relays](topics/swarms.md), [simulation and proofs](topics/simulation-proofs.md), [tests and merging](topics/tests-merging.md), [agents that wait](topics/agents-waiting.md), [sharing machines](topics/machines.md), [keeping done work](topics/keeping-work.md), [releases beside the old version](topics/releases.md) |
| [questions/](questions/) | questions to the open web and prompts for our own reviews, with a note on what was checked |
| [people.md](people.md), [firms.md](firms.md), [papers.md](papers.md) | the index, by weight for us |
| [data/](data/) | the same as JSON lines; the pages are made from it |
| [grok/](grok/) | each question and answer, with a note on what was checked and what Grok got wrong; [how to ask](grok/HOW-TO-ASK.md) |

## Find something

    python3 find.py merge queue

All words must be in the entry. It searches the data, the pages and the Grok texts.

## Add a source in one minute

1. Open the source and read it. A post about a study is not the study: say so in `sure`.
2. Copy a line in `data/sources.jsonl` and change it. `basis` is one of: measured by the author, simulated by the author, own figures of the author (method not shown), only said. `took` is "nothing yet" if nothing followed.
3. A new person or firm gets a line in `data/people.jsonl` or `data/firms.jsonl`. Only public, professional facts. Use they.
4. Run `python3 tools/pages.py && python3 tools/check.py`, then commit.

A new Grok round: a folder `grok/DATE-topic/` with question and answer as they are, and a README that says what was checked, what was wrong and what is not checked.

Pull requests are welcome. Whole articles do not belong in here, only short quotes with a link.

## Weight

3 = changed a decision of ours. 2 = useful, some of it used. 1 = good to know. The weight says nothing about the quality of a person or a firm.

## The nine sources that shaped our decisions most

1. **[Effective Swarm Riding for Engineers](https://www.paradigm.xyz/writing/swarms)**, Georgios Konstantopoulos, Paradigm. Decision: agents write no unit tests, simulation checks state and payments. (live)
2. **[The Dawn of Liquid Software](https://www.paradigm.xyz/writing/liquid-software)**, the same author. Decision: a clashing change is written again on the newest code (our own reading, not in the essay), and a rebuilt part runs beside the old one with answers compared. (decided, not live)
3. **[Rethinking the merge queue](https://x.com/larstalian/status/2111181902950637653)**, Lars Talian, Reason Machines. Decision: measure the gaps between steps, and let a new program only read beside the old one before it takes over. (decided)
4. **[From open change to production in 3 to 10 minutes](https://x.com/a1ter_nate_irl/status/2134072762167927002)**, a1ter_nate_irl. Decision: reuse green results by touched code, groups by area, one build. (started)
5. **[The OpenAI Performance Factory](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)**, Okay Zed and Cyrus Forbes. Decision: an agent ends when it waits, the task keeps the state, an event wakes it. (started)
6. **[What breaks at 2,508 merged changes](https://x.com/tvykruta/status/2135168877478736156)**, Tomas Vykruta. Decision: all tests run after the merge for changes that do not touch payments. (live)
7. **[Four things we changed](https://x.com/arnavshr/status/2137549173893251148)**, Arnav Sharma. Decision: one review for each change; a waiting agent gives up its place. (first live, second started)
8. **[Should you rewrite your whole test suite?](https://fin.ai/blog/should-you-rewrite-your-whole-test-suite)**, John McDowell, Fin. Decision: no real timers, the test moves the clock. (started)
9. **[We deleted 75 percent of our tests](https://x.com/hudson_gri/status/2122410630649115054)**, Hudson Griffith. Decision: ten tests stay, for faults that are costly and silent. (live)

Next in line, because it is measured and not used yet: [Swarm Scaling Laws](https://www.paradigm.xyz/writing/swarm-scaling-laws) by Dan Robinson and Josu San Martin.
