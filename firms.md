<!-- written by tools/pages.py from data/firms.jsonl; change the data, not this page -->
# Firms and open source projects

The link goes to the text that says most to us, not to the home page.

## Weight 3: changed a decision of ours (4)

| Who | Kind | Stands for | What we took | Why this weight | How sure |
|---|---|---|---|---|---|
| [Fin (Intercom)](https://fin.ai/blog/should-you-rewrite-your-whole-test-suite) | product company | Rewrite the tests, force speed by lint. | A clock the test moves. | Measured quality as well as speed. | we read the original |
| [OpenAI](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/) | AI lab | Tasks keep state, events wake agents, waiting is expensive. | Agent ends when it waits. | Many sources, several with real numbers. | we read the original |
| [Paradigm](https://www.paradigm.xyz/writing/swarms) | investment and research firm | Solid specs and simulation around code that agents rewrite; relays before long agents. | No agent-written tests, simulation, old and new side by side. | Three texts behind our decisions. | we read the original |
| [Reason Machines](https://x.com/larstalian/status/2111181902950637653) | company | Main stays green at more than 600 merges a day by cutting coordination. | Replay, then read-only beside the old program, then switch with a way back. | The best example of a safe replacement. | we read the original |

## Weight 2: useful, some of it used (33)

| Who | Kind | Stands for | What we took | Why this weight | How sure |
|---|---|---|---|---|---|
| [Anthropic](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic) | AI lab | Tests chosen by history, checks after the merge, sessions stored outside the machine. | nothing yet | Very large scale; the ideas travel, the tools do not. | we read the original |
| [Antithesis](https://antithesis.com/docs/workflows/pull-requests/) | testing company | Simulates whole machines with faults. | nothing yet | Costs more machine than we have; WarpStream shows what it finds. | we read the original |
| [Block](https://engineering.block.xyz/blog/the-missing-piece-for-local-ai-development) | payment company | A waiting line for builds; time limits count work, not waiting. | To try: a time limit does not run while a job waits. | Names the exact fault that costs us killed jobs. | we read the original |
| [Bun](https://bun.com/blog/bun-in-rust) | JavaScript runtime | Rewritten in Rust by about 64 agents on one machine. | Hard limits for memory and processors. | Closest to our server. | we read the original |
| [Cursor](https://cursor.com/blog/self-driving-codebases) | agent maker | Hundreds of agents on one machine; the disk is the next narrow place. | nothing yet | Tried things at a size nobody else shows. | we read the original |
| [Datadog](https://www.datadoghq.com/blog/ai/harness-first-agents/) | company | Lightest check first, then simulation, then proofs. | Order of checks. | Uses simulation and proofs together, as we do. | we read the original |
| [Depot](https://depot.dev/blog/how-to-choose-the-right-ci-runner-size) | CI provider | Measure the size a job needs. | Processors by use. | Shows tables, not only claims. | we read the original |
| [Dropbox](https://dropbox.tech/machine-learning/introducing-nova-our-internal-platform-for-coding-agents) | company | A program starts the tests and brings the agent back on a failure. | Same split as ours. | Clear split between the agent and the program around it. | we read the original |
| [Enterpret](https://x.com/arnavshr/status/2137549173893251148) | company | 442 merges in a day after four rules. | One review; places given back. | See Arnav Sharma. | we read a post |
| [exe.dev](https://blog.exe.dev/replace-your-ci) | company for virtual machines | All tests before the merge, in a small own queue; browser tests that heal. | Agents get the same check as the merge. | Good arguments, few numbers. | we read the original |
| [FoundationDB](https://apple.github.io/foundationdb/testing.html) | open source database | Where this kind of simulation became known. | One process, one seed, simulated clock and network. | Origin of our method. | we read the original |
| [GitHub](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day/) | company | Left hand made trains for a merge queue. | No hand made trains. | Same failure as ours: one bad member stopped all. | we read the original |
| [Google](https://hackthology.com/flake-aware-culprit-finding.html) | company | No queue before the merge, full runs after it, a model finds likely breaks. | Fits our plan to play a red run again before a change is blamed. | Best papers on finding the guilty change. | we read the original |
| [Kani](https://model-checking.github.io/kani/) | open source tool | Proves properties of Rust code within bounds. | Rust core parts get proofs, with the limits named. | Our tool for proofs. | we read the original |
| [Linear](https://linear.app/now/ci-bottleneck-reworked) | product company | Cut the fixed start cost of each test job. | Cut the fixed start cost first. | Same language and tools as ours. | we read the original |
| [Mergify](https://mergify.com/blog/dynamic-merge-queue-batch-size) | merge queue provider | Group only under load. | Group size follows the pile. | Admits that total merges did not rise. | we read the original |
| [Microsoft](https://github.com/microsoft/microsoft-ui-xaml/blob/main/docs/agent-staging/README.md) | company | Staging branch for agent changes; live count of flaky tests. | nothing yet | Open pilot that shows its own weak results. | we read the original |
| [Moab](https://engineering.moab.com/posts/subminute-ci/) | company | Run every test, but make it fast: load once, copy many times. | nothing yet | The opposite of choosing tests, and it works for them. | we read the original |
| [Nanocode](https://github.com/nanocodexyz/nanocode) | open source project | Sessions as one append-only log. | To compare with our own way of going on after a kill. | Open code for a problem we have. | we read the original |
| [Netflix](https://netflixtechblog.com/from-nine-hours-to-one-rethinking-how-netflix-runs-machine-learning-on-its-catalog-3c697eeed4e4) | company | Measure waiting apart from work. | Every job ends in one named result. | Best example of finding the waiting time. | we read the original |
| [Nx](https://nx.dev/blog/dynamic-task-packing-ultracache) | build tool | Pack tasks by measured use; cache each test file. | nothing yet | Benchmarks are their own. | we read the original |
| [OpenCSG](https://arxiv.org/abs/2612.45715) | company | Accept agent work on evidence, not on agreement. | One independent review; no agent tests as proof. | Measured how little agent-written tests prove. | we read the original |
| [Oxia](https://github.com/oxia-db/oxia/pull/2183) | open source project | Few seeds before the merge, thousands at night. | To decide: seeds by level. | Before and after in one pull request. | we read the original |
| [Paradigm 3](https://www.paradigm3.org/research/swarms/) | research group | Swarms are fast but not better. | Fresh starts. | Not Paradigm; checks the same question. | we read the original |
| [Prized](https://x.com/hudson_gri/status/2122410630649115054) | company | Deleted three quarters of its tests. | What to keep. | See Hudson Griffith. | we read a post |
| [Ramp](https://builders.ramp.com/post/merge-queues) | payment company | Merged without a queue as early as 2022; now background agents in snapshots. | The clash of two database steps. | Payment company with public details. | we read the original |
| [RisingWave](https://www.risingwave.com/blog/applying-deterministic-simulation-the-risingwave-story-part-2-of-2) | open source database | Outside services replaced by simulators; seeds by level. | Simulated outside services. | Public files show the real settings. | we read the original |
| [Stripe](https://stripe.dev/blog/selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-monorepo) | payment company | Run only tests that opened a changed file; at most two rounds for an agent. | Considered: choose tests by the files they opened. | Money, and one of the largest suites. | we read the original |
| [Tempo](https://github.com/tempoxyz/tempolang) | payment chain | Rebuilt its node several times and compares versions with each other. | Pattern: old, new and a slow simple version answer the same input. | Moves money; the closest to our kind of risk. Whether a rebuilt version serves users is not checked. | we read the original |
| [TigerBeetle](https://docs.tigerbeetle.com/concepts/safety/) | database for money | Simulation day and night, limits and assertions everywhere. | Model for money code: simulation first. | The strictest public practice. | we read the original |
| [Turso](https://github.com/tursodatabase/turso/blob/main/.github/workflows/rust.yml) | open source database | Known seeds before the merge, random ones after. | To decide: random seeds after the merge. | Clear reason: a red run must come from the change. | we read the original |
| [Warp](https://www.warp.dev/blog/fix-your-agent-verification-loop) | agent maker | Lean tests, then properties, then model checking. | nothing yet | Same direction as ours. | we read the original |
| [WarpStream](https://www.warpstream.com/blog/deterministic-simulation-testing-for-our-entire-saas) | streaming product | A whole service with SQL database in a simulation. | Shows that it can be done for a web service. | Nearest product shape to ours. | we read the original |

## Weight 1: good to know (17)

| Who | Kind | Stands for | What we took | Why this weight | How sure |
|---|---|---|---|---|---|
| [AI Research at Salesforce](https://x.com/Haroon_Rebel/status/2137789727608574348) | research group | Rival versions of files in most multi-agent tasks. | Two agents never in one file. | Study not read, only a post about it. | we read a post |
| [Blacksmith](https://www.blacksmith.sh/blog/how-blacksmith-runs-10-million-jobs-per-day) | CI provider | One scheduler that sees all machines beats many that ask. | nothing yet | Seller; good post on scheduling. | we read the original |
| [CircleCI](https://circleci.com/blog/parallel-coding-agents/) | CI provider | Start no new agent while finished work waits. | nothing yet | Seller; figures over all customers. | we read the original |
| [Cognition (Devin)](https://cognition.com/blog/what-we-learned-building-cloud-agents) | agent maker | Save the whole machine while the agent waits. | nothing yet | Idea good, tool too large for one server. | we read the original |
| [iii](https://x.com/sairahul1/status/2132514542131536196) | company | An observer watches the job, the agent sleeps. | nothing yet | Demo only. | we read a post |
| [Imbue](https://imbue.com/blog/offload) | company | Send the slow browser suite to many small machines. | nothing yet | Costs money for each run. | we read the original |
| [Meta](https://arxiv.org/abs/2605.30208) | company | Low-risk changes land without a person. | nothing yet | Needs a long history that we do not have. | we read the original |
| [nanoclimb](https://github.com/paradigmxyz/nanoclimb) | open source project | Relays and swarms on a score. | nothing yet | Only for work with a score. | we read the original |
| [Robosled](https://github.com/robosled/robosled/blob/main/docs/measured.md) | open source tool | Starts a command only when its memory is free. | nothing yet | Careful measurement by the author. | we read the original |
| [S2](https://github.com/s2-streamstore/s2/pull/827) | streaming product | A fixed small list for each change, a fresh block each night. | nothing yet | Same pattern as Oxia. | we read the original |
| [Sazabi](https://x.com/shcallaway/status/2106142042405453879) | company | Deleted 800,000 lines of unit tests. | nothing yet | We have not found a result yet. | we read a post |
| [Shopify](https://shopify.engineering/under-the-river) | company | Session, loop and sandbox are three parts; two may be thrown away. | nothing yet | Clear split, few numbers. | we read the original |
| [Sierra](https://sierra.ai/blog/agency-secure-scalable-sandboxes-for-agents) | agent maker | Idle agents sleep and wake on a message. | nothing yet | Waits for people, not for tests. | we read the original |
| [Slack](https://slack.engineering/speck-we-moved-the-agent-not-the-work/) | product company | The agent moved out of the machine that does the work. | nothing yet | Three designs in nine months, honestly told. | we read the original |
| [Tuist](https://x.com/tuistdev/status/2134052866465697993) | build tool | Pick tests by coverage. | Second case for reuse by covered code. | Product news. | we read a post |
| [Turborepo (Vercel)](https://turborepo.dev/docs/guides/ai) | build tool | Worktrees on one machine share one cache. | nothing yet | To check in our own build. | we read the original |
| [Uber](https://arxiv.org/abs/2501.03440) | company | Predict build time so that small changes pass large ones. | nothing yet | Far larger than we are. | we read the original |
