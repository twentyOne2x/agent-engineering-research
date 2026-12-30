# Liquid software

In one sentence: agents may write code again at any time, as long as a solid world of specs, invariants, checks and data stays around it.

## What the best people do

- [The Dawn of Liquid Software](https://www.paradigm.xyz/writing/liquid-software) (Georgios Konstantopoulos, Paradigm, 17 December 2026) asks one question: what stays frozen and what stays fluid. Frozen: specs, invariants, "evaluators you can't game", sandboxes, proxies. Fluid: the code between them. Only said, no numbers.
- In the same essay a new build gets the same live traffic as the old one. A comparison checks the answers and the invariants. Traffic moves in steps: mirror, small share, all. When the new build fails, users stay on the old one.
- Their own example of the split is fuzzing: the runner, the saved inputs and the checks are frozen, the agent changes only the part that makes new inputs, and a worse one is rolled back.
- [tempolang](https://github.com/tempoxyz/tempolang) puts the rules of a payment ledger into the compiler. A slow, simple interpreter is the spec, and the fast versions are compared with it.
- [A Tempo node in Zig](https://x.com/gakonst/status/2118112656628629663): 10x fewer lines and 7x less build time by the author's own words, and "very alpha".
- [Bun in Rust](https://bun.com/blog/bun-in-rust): the largest rewrite by agents in this index, with the old test suite as the judge.
- The first use of the words in this sense that we found is [Patrick Collison, 31 October 2026](https://patrickcollison.com/dispatches/liquid-software). It is about personal apps that their user changes by typing a wish.

## Where they disagree

- Patrick Collison leaves open whether such software can be secure and easy to maintain. Paradigm says yes, if the solid part is good.
- Paradigm names its own weak point: "who verifies the specs?" A missing rule in the spec is a hole in every version.
- Nobody we read shows a full cycle (new build, comparison, take over) for a product with users, a normal database and outside providers. The essay warns: "your database state still needs to be stable, or migrated".

## What we do

- Decided on 30 December 2026: an approved change that clashes with newer code is written again on the newest code, from its one sentence of purpose and its proof. The old version is only a reference. This is our own reading. The essay does not speak about rebasing.
- Decided on 30 December 2026, not live: a rebuilt part runs beside the old one, and answers are compared before it serves anybody.
- Planned as frozen: interfaces, database steps, money rules and saved rounds.

## What we should try next

1. Count for each clash: minutes to write it again, and whether a fix of the first version was lost. Without that number the rule is only a belief. Look after 1, 2, 3 and 7 days.
2. Write down the frozen list for one area before anything in it is written again.
3. Add a slow, simple version of the ledger as a third voice when old and new disagree.
