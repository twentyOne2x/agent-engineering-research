# Deterministic simulation and proofs

Deterministic simulation: the real code runs with a simulated clock, network and storage, all from one seed. The same seed gives the same run, so every fault can be played again. A proof checks one written property for all inputs within bounds.

## What the best people do

- [FoundationDB](https://apple.github.io/foundationdb/testing.html): a whole cluster in one process on one thread, with faults. Tens of thousands of simulations each night, by their own words.
- [TigerBeetle](https://docs.tigerbeetle.com/concepts/safety/): simulation day and night on 1,024 processor cores for a database that keeps money.
- [WarpStream](https://www.warpstream.com/blog/deterministic-simulation-testing-for-our-entire-saas) puts a whole service into the simulation, with its SQL database and the sign-up. It is the nearest product shape to ours.
- [Oxia](https://github.com/oxia-db/oxia/pull/2183) sets the number of seeds by level: 8 for a change, 64 on main, 4,096 at night. The job went from 40 min 32 s to about 6 minutes.
- [Datadog](https://www.datadoghq.com/blog/ai/harness-first-agents/) uses the lightest check that can prove a change wrong: simulation in seconds, bounded proofs in about a minute.
- [Kani](https://model-checking.github.io/kani/) proves a property of Rust code, shows a counterexample, or runs out of resources. It has no support for concurrency.
- [Dan Luu](https://danluu.com/agentic-testing/) measured 160 runs for each condition: agents told to fuzz mostly sent useless random bytes. The 10 that made structured inputs found real bugs half the time.
- New to it? Start with [Unmesh Joshi's article](https://martinfowler.com/articles/deterministic-simulation-testing.html).

## Where they disagree

- Random seed or fixed list before a merge? [TigerBeetle](https://tigerbeetle.com/blog/2025-11-28-tale-of-four-fuzzers/) takes a new random seed each time and accepts that a harmless change may turn red. [Turso](https://github.com/tursodatabase/turso/blob/main/.github/workflows/rust.yml) plays known seeds before the merge and random ones after it.
- Keep failing seeds? [Moonpool](https://pierrez.github.io/moonpool/part2-foundations/03-seeds.html) says an old seed goes stale when the code changes, so keep only seeds that reach new places. Others keep every failing seed.
- Is simulation enough? Paradigm bans unit tests written by agents and puts simulation in their place. The Claude Code team keeps whole journeys, properties and old against new. Hudson Griffith keeps tests against a real database.
- Simulated providers: nobody we read shows how to keep the pretend provider true to the real one over time.

## What we do

- Since 21 November 2026 agents write no unit tests. State and payments are checked by simulation, with one seed, a simulated clock and network, and checks after each step.
- We tried a smaller set of saved rounds. It missed old faults that the full list catches, so the full list stays.
- Planned: a rewritten core part in Rust gets Kani proofs before it takes over. We say "proved" only together with the bounds and what is left out.

## What we should try next

1. Seeds by level, as Oxia does: few for a change, more on main, many at night. Not decided yet.
2. Give agents a ready input generator and ready checks. Do not ask them to "fuzz".
3. Count which places in the code the saved rounds reach, then drop rounds that add nothing, but only when the rest still catches every old fault.
4. Compare the pretend providers with recorded real answers once a day.
