# How do large teams share machines between agents, tests and merging? (31 December 2026)

Our test server was 95 percent busy and new tests waited, so we asked how others share machines. The questions below are as they were sent to a web search. What we took is on [the page about machines](../../topics/machines.md).

## The questions

1. Anthropic engineering blog CI infrastructure Claude Code agents test selection merge queue compute how we run many agents
2. OpenAI engineering blog Codex harness engineering agents CI throughput merge pull requests per engineer ephemeral environments worktree
3. Cognition Devin engineering blog virtual machine snapshots isolated VM per agent infrastructure blockdiff parallel sessions
4. Cursor engineering blog background agents scaling long-running autonomous coding hundreds of agents CI bottleneck machines resource contention
5. OpenAI engineering CI infrastructure monorepo test capacity agents Codex Buildkite spot priority queue "CI" scaling 2026 how we
6. engineering blog 2026 coding agents CI compute priority classes preemptible batch jobs merge queue first agent sandboxes overcommit CPU utilization target
7. OpenAI Pando Git backend engineering post monorepo push latency merge reliability agents

To the Borg paper we asked: which priority classes are there, and what happens to a job that is pushed out? Who may use resources that are reserved and idle? What would separate machines cost? Who is slowed or stopped first when processors or memory run out? How much slower does a job get on a shared machine?

## The step back

When many alarms ring at the same time we use this prompt before any repair:

> List every open alarm with its number now, its goal and since when it rings. Group them by common cause, not by the program that reports them. For each cause say: within a fifth of the goal, more than three times away, or between. Close to the goal gets one small repair. Far from it gets a rebuild with one number to judge it, and no more small repairs beside it. Name one holder and one piece of work for each cause. Read the number again after a whole day.

On 31 December it turned 24 open alarms into five causes. Whether the numbers follow is not known yet.

## What was checked and what was not

- Read in the original: the places we quote from Borg, Google's article on capacity, the SRE chapter, Anthropic on test selection and on source control, OpenAI on Git and on harness engineering, Cognition on cloud agents, Cursor on self-driving codebases.
- Read in part: the Pragmatic Engineer on OpenAI, because the rest is for paying readers.
- Not found: a text by Anthropic, OpenAI, Cognition or Cursor on priorities between agents, tests and merging on shared machines, or on a target for how busy the machines should be. That does not mean they have none.
- The search summaries were wrong or thin in places. One said that nothing on limits of machines was in Cursor's articles; the second article has a whole part on it. So open the source.
