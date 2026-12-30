# Agents that wait

## What the best people do

- End the agent and wake a new one by an event. The [OpenAI Performance Factory](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/) keeps the state in the task, so any agent can go on.
- [Cursor](https://cursor.com/docs/cloud-agent/capabilities) has written rules for it: subscribe to a result, end the turn, be woken in the same conversation, and at most 10 automatic repairs for each change.
- Watching belongs to a program without a model: [Zhijie Shen](https://x.com/z_j_s/status/2136852753519669625) spent about 65 percent of the weekly fresh tokens on waking a watcher. Steve Yegge says the same in four words: "crons watch, models act".
- Put finished work into other hands: Yegge's Portcullis closes out finished changes, so the builder is free at once.
- Give the place back: [Arnav Sharma](https://x.com/arnavshr/status/2137549173893251148) had 135 of 180 agents waiting while 190 tasks were in line. Now an agent stops after 5 minutes.
- Measure waiting apart from work: [yeemio](https://x.com/yeemio/status/2135611333500342656) found 71 percent of the clock was waiting, and 91 of 101 status checks asked agents that had already finished. [Netflix](https://netflixtechblog.com/from-nine-hours-to-one-rethinking-how-netflix-runs-machine-learning-on-its-catalog-3c697eeed4e4) did the same for machine jobs before touching a model.

## Where they disagree

- Same conversation or a fresh one? Cursor wakes the same one. [yeemio](https://x.com/yeemio/status/2137432883916841141) shows the price: after 4 hours or more, 14 of 14 restarts read everything again. The relay studies prefer a fresh agent anyway.
- Freeze the machine or end the process? Cognition and Tensorlake freeze a whole small machine. OpenAI and Dropbox end the agent and keep the state outside.
- Can a program see a stall? Zhijie Shen's first detector flagged 9 normal runs and missed 6 real stalls on test traces. Symphony by OpenAI simply uses 5 minutes without a sign of life.
- Events alone or events with a slow check? [JustPlainOrange](https://x.com/JustPlainOrange/status/2137227746032169029): missed events do not come again, so read the real state after a break.

## What we do

- Agents start no tests and do not watch them (since 25 December 2026). A program starts the work and wakes the agent.
- What is still missing: the restarted agent waits for a free place. We counted 340 hours in 636 cases after a test, and 307 of them were only waiting for a place.
- 27 percent of the builders' time in one day (counted on 29 December) still went into watching a test run.
- An alarm that starts a repair agent by itself is on. Alarms that only tell somebody did little: in 310 of 373 cases nothing was started.

## What we should try next

1. Keep the place question and the wake question apart: a woken agent with finished work goes before new work.
2. A form that says what happens on green and on red, carried out by a program, so that most waits need no agent afterwards.
3. After a wait of more than an hour start fresh from a short note, and count whether that is cheaper.
4. Every event names who caused it, so that nobody wakes on their own result.
