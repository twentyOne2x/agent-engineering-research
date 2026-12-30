# Releases beside the old version

The new version gets the same input as the old one. Answers are compared. Only then does it serve anybody.

## What the best people do

- [Paradigm](https://www.paradigm.xyz/writing/liquid-software) describes the whole path: mirror the traffic, compare answers and invariants, then a small share, then all. Only said, no numbers.
- [Reason Machines](https://x.com/larstalian/status/2111181902950637653) did it for a merge program: 30 days of own history played again, then read-only beside the old queue. On the first day the new one wanted to take back a good change, because it read a cancelled run as a failure. The read-only step caught it. One command goes back to the old one.
- [The Claude Code team](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) names the method "differential": the old system is the oracle.
- [tempolang](https://github.com/tempoxyz/tempolang) compares three voices: the fast version, a slow simple one and the older Rust code.
- [Tomas Vykruta](https://x.com/tvykruta/status/2135168877478736156) releases only from a frozen branch and compares pages of the test site with the live site.
- [Hudson Griffith](https://x.com/hudson_gri/status/2122410630649115054) deleted three quarters of the tests but plays all whole journeys before a release to customers.

## Where they disagree

- How the change to the new version happens: in steps with live traffic (Paradigm), or in one switch with one command back (Reason Machines).
- What the oracle is. The old version also has faults, so "same answer" is not always "right answer". The Claude Code team keeps a list of approved differences.
- The database. Mirrored writes cannot simply go to the same tables. No source here solves it in detail.
- A rebuilt payment node in service for users: we found no proof of it. [The post](https://x.com/gakonst/status/2118112656628629663) says "very alpha".

## What we do

- A release goes to a test server first, where bots play all day.
- Decided on 30 December 2026, not live: a rebuilt part runs beside the old one, gets the same input, and answers are compared before it serves anybody. It goes part by part.

## What we should try next

1. Play recorded rounds through both versions before any live mirror.
2. A list of approved differences, each with its reason. Everything else stops the switch.
3. One command back, tried on a test server before the first switch.
4. Never mirror a payment. Compare what would be booked, and pay once.
5. Let the new version only read for some days and look at what it would have done. Reason Machines found its worst fault this way.
