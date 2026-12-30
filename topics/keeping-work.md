# Keeping done work: checkpoint and resume

The question behind this page: why is work thrown away when a job runs over its time, and how do others avoid it?

## What the best people do

- State lives outside the process. [Nanocode](https://www.paradigm.xyz/writing/nanocode) writes one row for each turn into a log that is only added to, so any worker can go on after a crash. [Anthropic](https://www.anthropic.com/research/managed-agents) and [Shopify](https://shopify.engineering/under-the-river) split the lasting session from the loop and the machine, which may both be thrown away.
- A green part counts and is not played again: [a1ter_nate_irl](https://x.com/a1ter_nate_irl/status/2134072762167927002) by the code a test touches, [gilescope](https://x.com/gilescope/status/2123278057683460529) by the hash of the whole tree.
- A time limit counts work, not waiting. [Block](https://engineering.block.xyz/blog/the-missing-piece-for-local-ai-development) built a waiting line for builds and saw jobs killed because the limit ran while they were still in line.
- Do not start what cannot finish: [Robosled](https://github.com/robosled/robosled/blob/main/docs/measured.md) starts a command only when enough memory is free.
- Start from a ready state: Ramp, Cursor, CircleCI and Codex keep a prepared copy of the machine, renewed on a timer.
- Snapshot the running machine: [Cognition](https://cognition.com/blog/what-we-learned-building-cloud-agents) saves memory, processes and files while an agent waits.

## Where they disagree

- How much to save. OpenAI removed a cache from its release runs after 289 runs, because saving took minutes and loading almost never helped. Others live from their caches.
- Repeating a step. Nanocode repeats read calls after a crash. For steps with an outside effect (a payment, a message) that is wrong: [yeemio](https://x.com/yeemio/status/2121644311762833769) says an unknown outcome is not a failure, so look at the destination before trying again.
- Keep the conversation or only the result. See [swarms](swarms.md).

## What we do

- What we did wrong: a killed test job started again with the same limit, and the parts that had passed were thrown away. In one week about 250 jobs were cut off, 215 machine hours, mostly because the server was too full.
- Ordered on 30 December 2026, not live: more time after a kill, and passed parts are kept.
- Partly in use: a green result counts again for the same source tree.

## What we should try next

1. Save the result of each part at the moment it ends, under the hash of what it read. A restart then plays only the rest.
2. Let the limit count processor time that the job really got, not the time on the wall.
3. Never start the same job a third time with the same limit. Start an agent that looks for the reason.
4. Show every day: hours thrown away, by reason. The aim is a number close to zero, not a smaller table.
