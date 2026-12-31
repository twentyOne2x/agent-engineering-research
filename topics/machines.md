# Sharing machines between agents, tests and merging

State on 31 December 2026. Nobody we found has published how an AI firm shares its test machines by priority. The two rules we use come from Google papers of 2015 and 2020. The AI firms write about the load and about what they rebuilt.

## What the best people do

- Give each job a class. In [Google's Borg](https://research.google.com/pubs/archive/43438.pdf) production goes before batch, and batch may be pushed out and is then often started elsewhere. Separate machines for the two would need 20 to 30 percent more machines.
- Stay below full. [Google's capacity article](https://sre.google/static/pdf/login_winter20_10_torres.pdf) sets a target for each resource, because some software misbehaves before 100 percent. It gives no number to copy.
- Count the resource, not the job. The [SRE book](https://sre.google/sre-book/handling-overload/) uses processor time. [Nx](https://nx.dev/blog/dynamic-task-packing-ultracache) packs jobs by what they used in earlier runs.
- Find the number of side by side jobs by trying. In [Codex](https://github.com/openai/codex/pull/31352) 8 build jobs were 19 to 29 percent faster and 12 were slower, although the processors were only 40 percent busy on average.
- Run fewer tests. [Anthropic](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic) had 25 times more test jobs in six months and picks tests for each change by past results and touched packages.
- Take away the work around the test. Anthropic's [own source control](https://www.anthropic.com/research/redesigning-source-control) made checkouts so much faster that its test machines got 25 percent of their processor capacity back.
- Let a waiting agent use nothing. [Cognition](https://cognition.com/blog/what-we-learned-building-cloud-agents) saves the whole small machine, switches it off, and resumes when the test result or a comment arrives.
- Look past the processors. [Cursor](https://cursor.com/blog/self-driving-codebases) ran several hundred agents on one large machine. After memory was limited, the disk became the hot spot, because all of them compiled. Splitting the project into packages helped most.
- Lend what is idle. [Modal](https://modal.com/blog/sandbox-bursting) reserves an eighth of a core for each sandbox and lets it use free processors far above that.

## Where they disagree

- Does too much work at once lose work? [Daytona](https://www.daytona.io/dotfiles/when-2000-agents-share-one-cpu) saw finished jobs stay almost flat on a full machine. In a [test with Claude Code](https://arxiv.org/abs/2612.33685) processor time for each agent doubled, from 6 to 12 or 13 seconds. In Borg 10 percent more load cost less than 2 percent. Only a trial on the own machine answers it.
- One large machine or one small machine for each agent? Cursor took one large one for its research, Cognition gives each agent its own.
- Patch or rebuild? Anthropic's three quick repairs of the test picker held 70 days, 29 days and less than one day. The rebuild took one engineer three weeks.
- Can a queue be too careful? In [CPUPlumber's](https://github.com/Wh-tjsxi/CPUPlumber/blob/main/docs/BENCHMARKS.md) own test the careful queue needed up to twice as long as starting everything at once.

## What we do

- We had classes but counted places. On 31 December our server with 32 threads had promised 112 processors to 28 containers and was 95 percent busy.
- Corrected the same day: we first wrote that one share of a long test cost 46 processor minutes on a calmer machine and 109 on the full server. Those numbers were run time with the waiting inside. Counted by the system, a run that showed 113 minutes used 33 processor minutes. It got 2.7 of the 12 processors it was promised. So the full machine made the test slower, and nothing shows that it made it dearer.
- Since 31 December a trial: at most the 32 threads are promised, the target is 80 percent on average, merging and releases go first, the rest goes to two other computers.
- It stays only when more jobs end in an hour. There is no result yet. After the correction we expect single jobs to get faster, and not clearly more finished jobs.
- Pushing out is not built. In two hours only 14 ordinary jobs ran there, about 80 minutes in all, so there was almost nothing to push out.

## What we should try next

1. Record for each kind of job the processor time the system counted, never the run time, and book by that.
2. Try three numbers of side by side jobs for the longest test and keep the one with the most finished work.
3. Look at disk and memory in the same hour, not only at processors.
4. Count the hours lost by pushing out. If they are more than the hours won, drop that rule.
