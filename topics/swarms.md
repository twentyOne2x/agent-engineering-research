# Swarms and relays

A swarm is many agents at one time. A relay is one agent after another, where the next one gets only the best result so far.

## What the best people do

- [Swarm Scaling Laws](https://www.paradigm.xyz/writing/swarm-scaling-laws) (Dan Robinson and Josu San Martin, Paradigm, 18 December 2026) is the best measured text here: more than $75,000 of runs. In 1,027 long runs no large new idea came after the first $20. A relay swarm of 4 agents for $400 beat 128 agents for $3,481.
- What the next agent gets decides a lot: with the old workspace 0 percent found the new idea, with only the clean file 27.8 percent.
- [Fork-and-Flush](https://arxiv.org/abs/2610.07447) and [Scaling Discovery Requires Forgetting](https://arxiv.org/abs/2610.20563) reach the same main point on other tasks: a fresh conversation gets out of a dead end. We read the abstracts only.
- [Agensh 1.5](https://arxiv.org/abs/2612.26966) (Microsoft Research) lets an agent end when it is done, and a fresh one takes the place. The numbers come from a post about the paper.
- [Cursor](https://cursor.com/blog/self-driving-codebases) ran several hundred agents on one large machine. Locks and the disk were the limits, not the model.
- [Garry Tan](https://x.com/garrytan/status/2136219911873855935): 24 threads merged as much as 165, on one day compared with one day.

## Where they disagree

- Are swarms better or only faster? [Paradigm 3](https://www.paradigm3.org/research/swarms/) (not Paradigm): about 6 times faster, about 7 percent worse. [Alana Goyal](https://basecase.vc/notes/studying-swarms/): no clear win on maths. Paradigm itself says its swarms were not better than long relays with statistical certainty (p = 0.31 to 0.46).
- Should agents talk? [Park and others](https://arxiv.org/abs/2609.21032) say a talking team can do what independent agents cannot. Paradigm did best when agents shared only the best solution.
- Keep the workspace or not? Fork-and-Flush keeps it, Paradigm found that old tools in it do harm.
- Skills and orchestration: Paradigm says "Skills don't work, harnesses do" and advises against orchestration. OpenAI and Stripe describe a good deal of it.
- Almost all of this is measured on tasks with a score. Building a product has no single score, and Paradigm says relays do not fit work with a costly start.

## What we do

- About 25 agents work in parallel on one repository, by what we wrote in our prompts of 29 and 30 December.
- Many narrow tickets clashed with each other. Fewer and wider tickets went better.
- Orders passed down through several levels were dropped, and so was priority chosen by whoever books a ticket.

## What we should try next

1. A relay for repairs: after two failed attempts a fresh agent gets the best version and three lines about what was ruled out. Count how many of them succeed against going on with the old agent.
2. A relay for speed work, where a score exists.
3. One agent for one part of the code, and shared pieces first in a small change of their own.
