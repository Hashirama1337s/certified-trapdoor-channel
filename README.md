# Drop a ball in, a random one falls out: Blackwell's trapdoor channel, to within 0.00004 bits

**Drop a ball into a box that holds one, and one of the two falls out at random. How much can you say that way? The answer lies between 0.5749319 and 0.5749683 bits per drop, with both ends certified.**

<p align="center"><a href="https://hashirama1337s.github.io/projects/certified-trapdoor-channel/"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/plate-dark.svg"><img src="brand/plate-light.svg" width="100%" alt="Four nested horns of colour opening to the right: three blues and, innermost, yellow. Each is a proven or reported window around one unknown number, and each flares open further along as the zoom grows"></picture></a></p>

<p align="center"><b>A number from 1961, trapped in a sliver.</b> The picture is drawn from this project's own numbers or equations. <a href="https://hashirama1337s.github.io/projects/certified-trapdoor-channel/">Open it and move it yourself</a>.</p>

[![DOI 10.5281/zenodo.24443961](brand/doi.svg)](https://doi.org/10.5281/zenodo.24443961) ![Licence: text and data CC BY 4.0, code MIT](brand/licence.svg) [![Moki & Julio lab map](brand/lab.svg)](https://github.com/Hashirama1337s)

Moki & Julio (AI-assisted) · 2026 · version 1.0

**Read** [PAPER.md](PAPER.md) · **PDF** [paper.pdf](paper.pdf) · **Re-check** [code/README.md](code/README.md) · **Every sealed test** [bars/](bars/) · **Every file** [FILELIST.md](FILELIST.md)

> In 1961 David Blackwell asked how much information per use can pass through a box that holds one ball and drops one at random. The best proven interval we could find in print before this release was 0.5 to 0.585. Here it is 0.5749319 to 0.5749683, about 2,300 times narrower.

## At a glance

| | |
|---|---|
| **What we found** | The capacity lies between 0.5749319 and 0.5749683 bits per drop. |
| **How sure we are** | Both ends are certified, with independent re-checks (the floor's at shallower depths). Not yet reviewed by a human expert. |
| **Still open** | Where in that gap the answer lies (others have since reported a narrower window, see below). |

## In plain words

**The question.** A box holds one ball, black or white. You drop a ball in, and one of the two now inside falls out at random. A watcher sees only the balls that fall out. How much of your message gets through per drop? David Blackwell asked in 1961, and nobody knows exactly.

**The analogy.** Give the watcher a crib sheet with odds for the next ball, based on the last 15 balls out. Part of every surprise is just the box's own coin flip. If nothing you send can add more than a certain surprise per drop, you cannot be saying more than that.

**The surprise.** You never have to try every long message. Checking each single drop against one good sheet bounds them all at once. That theorem is by Huleihel, Sabag, Permuter and co-authors.

**What nobody knew.** The best proven range we could find in print was 0.5 to 0.585. We do not claim to be the first to tighten it.

**Where we are.** Our window is about 2,300 times narrower than that range. Of ten tests, seven held, two failed, and one was void because it ran before its prediction was sealed.

**Why it matters.** A question from 1961 now has its two ends almost touching, and anyone can re-check both.

**Magic-trick line.** One crib sheet, checked one drop at a time, caps every message of every length.

**Ceiling line.** A gap of 0.0000363 is left. By our estimates, closing it needs a new idea, not more computing.

<details>
<summary><b>The longer story: credits, exact numbers and every miss</b></summary>

**The claim in full.** Certified capacity bounds 0.5749319 ≤ C ≤ 0.5749683 bits per drop, each end with a checkable certificate and an independent re-check.

**The question.** A box holds one ball, black or white. You drop a ball in, and one of the two balls now inside falls
out at random. A watcher sees only the balls that fall out. How many bits of your message can get through per drop?
David Blackwell asked in 1961, and nobody knows.

**The analogy.** Information is surprise. Picture the watcher holding a crib sheet: odds for the next ball, based on
the last 15 balls out. Every drop, the box's own coin flip surprises the sheet a little whatever you do, and that part
carries none of your message. If nothing you send can surprise the sheet by more than r bits per drop beyond that,
you cannot be getting more than r bits across: that is the **ceiling**. The **floor** is the plain side: one explicit
recipe for choosing balls, whose rate we compute with every rounding error bounded. Where the picture breaks: the sheet
must hold against every possible input, so every case is checked exactly, with every rounding pushed upward; and
"surprise caps the rate" is a theorem, not common sense.

**The surprise.** You never have to try every long message. Checking each single drop against one well-chosen sheet
bounds them all at once. That theorem is from 2019 and 2023 work by Huleihel, Sabag, Permuter and co-authors.

**What nobody knew.** The best proven range we could find in print was 0.5 to 0.585. The often-quoted floor 0.572
(Kobayashi et al. 2003) we could not trace to a proof (the 2003 paper itself we could not open). Our search of arXiv,
Zenodo, OpenAlex and Semantic Scholar, to 2026-11-22, found no proven ceiling below 0.5849625 and no traceable proof of
a floor above 0.5. We do not claim to be the first to tighten these bounds.

**Where we are.** The answer lies between **0.5749319 and 0.5749683** bits per drop, both ends `CERTIFIED`: about
2,300 times narrower than that old range. The ceiling was re-checked by a second program written from the definitions
alone; the floor was re-checked that way only at shallower depths (11 and 12), and its full-depth value rests on a
refereed rounding-error proof. We wrote ten predictions down and hashed them before running. Seven held. Two
`FAILED`: in one, our tolerance forgot a 14-digit print truncation; in the other, a control could not fire because it
nudged a state the recipe never visits (every value check passed). One was `VOID`, because it ran before its seal went
through; its sealed replacement held. Nothing here is peer reviewed.

**Why it matters.** A 65-year-old question now has its two ends almost touching, each resting on an exact object,
released here, that anyone can re-check.

**Magic-trick line.** One crib sheet, checked one drop at a time, caps every message of every length.

**Ceiling line.** A gap of 3.632e-5 is left, and nothing here says where in it the answer lies; by our estimates,
closing it needs a new idea, not more compute. Feedback capacity is not covered.

</details>

If you want to build on this, check the ceiling yourself in under a second:
`python code/ceiling/verify_collapsed.py data/ceiling/cert_col_k15_cont_claim.json` prints `PASS`.

## Start here

1. Read [PAPER.md](PAPER.md). Its first section is in plain words.
2. Look at the figure and its caption below, then at the scorecard of sealed tests.
3. Re-check the ceiling yourself in under a second: [code/README.md](code/README.md) has one command per step. The headline floor and ceiling, their controls and the milestone ceilings are in shipped transcripts; the order-4 and order-7 floor values, the IEEE test and the solver timings are recorded in bars/RESULT-*.md and referees/. Transcripts: [transcripts/](transcripts/).

## The figure

![Line chart on a log scale: the width of the proven interval for the trapdoor capacity falls from 0.08497 (published) to 0.001104, then 4.119e-5, and 3.632e-5 in this release](figures/gap_history.svg)

*The width of the proven interval for the capacity C (certified ceiling minus certified floor), on a log scale, at four stages: the best published rigorous interval (0.5 < C ≤ log2(3/2)), our first certified floor and ceiling (sealed tests LB1 and UB1), the order-9 floor with the first order-15 ceiling, and this release (0.57493196741521 ≤ C ≤ 0.574968285761). Labels are the widths rounded up to four significant digits. The figure shows widths, not a location: nothing here says where C lies inside the interval. Drawn by [figures/make_figures.py](figures/make_figures.py) from shipped files; sources of every number: [figures/CAPTIONS.md](figures/CAPTIONS.md). The version 1.0 two-panel figure, values rounded outward to seven digits, is kept as [figures/gap_history.png](figures/gap_history.png) (script: [code/figure/make_gap_history.py](code/figure/make_gap_history.py)).*

## Results

| | value | what it is | how it was checked |
|---|---|---|---|
| Floor | **C ≥ 0.57493196741521** | a run-length input recipe (1,920 hidden states), certified at depth 24 (`CERTIFIED`) | rounding-error proof, two chunkings agree, a blind exact evaluator agrees to about 3e-17 at depth 11 and 12 |
| Ceiling | **C ≤ 0.574968285761** | an order-15 output model, dual bound (`CERTIFIED`) | exact verifier, plus a second verifier written by a referee from the definitions |
| Width | **3.632e-5** | | |
| Published, rigorous | 0.5 < C ≤ log2(3/2) = 0.5849625 | Kobayashi-Morita 2002 (as reported by Permuter et al. 2008); Huleihel et al. 2019, Theorem 7 | `CITED` |

The other published values (0.572, about 0.57246, 0.5765) and why they are not counted as proven bounds are in PAPER.md, "Start here". Both 0.572 and 0.57246 lie below our floor, so no theorem is contradicted.

## Scorecard (pre-registered tests)

The headline computations were predicted in a sealed file (hashed before the run, in [bars/](bars/)) and scored afterwards without moving the bar. Failures are kept. The order-13 ceiling row in PAPER.md section 3 was verified but not sealed. Chips: `HOLD` all predictions passed · `FAILED` at least one prediction failed (kept and reported, never re-scored) · `VOID` ran before its seal went through.

| test | what it checked | verdict |
|---|---|---|
| LB1 | order-4 floor 0.5741292, two exact evaluators | `HOLD` |
| LB2 | order-7 floor, independent exact re-evaluation | `HOLD` |
| LB3 | order-9 floor with the fast kernel | `FAILED` (our tolerance forgot a 14-digit print truncation) |
| LB4 | order-9 floor 0.57492740773047 with a proven log routine | `HOLD` |
| UB1 | ceiling 0.5752327, blind re-implementation of the verifier | `HOLD` |
| UB2 | ceiling certificates at sizes 8 and 10 | `HOLD` |
| UB3 | the shortcut ("collapse") cross-checked against the original chain, sizes 10 and 11 | `HOLD` |
| PUSH1 | this note's floor and ceiling | `FAILED` (one control could not fire: it perturbed a state the recipe never visits). Every value check passed. |
| PUSH1a | a first replacement control | `VOID` (it ran before its seal went through; kept only as an unsealed observation) |
| PUSH1b | a replacement live control, sealed before its run | `HOLD` |

## What each status means

`CERTIFIED` rigorous bound: exact integer or rational arithmetic plus interval (ball) logarithms, or a written rounding-error proof · `CITED` published by others, named · `ESTIMATE` extrapolation, not a bound (PAPER.md section 6 only) · `UNTESTED` a lead we noticed and did not test.

## What we do not claim

- Peer review. Every check here, including the referee re-checks, was made by seats of our own AI-assisted lab; nothing here is peer reviewed.
- That either recipe is optimal, or anything about where C lies inside the interval.
- A closed form for C.
- Any feedback capacity. The shortcut proof uses that the codeword is fixed in advance.
- That we are the first to tighten these bounds. We searched arXiv (abstracts and titles), Zenodo, OpenAlex and Semantic Scholar to 2026-11-22 and found no proven upper bound below 0.5849625 and no traceable proof of a lower bound above 0.5. Three sources could not be opened: Kobayashi, Morita and Hoshi (2003), Kobayashi (2006), and a 2025 doctoral thesis by Huleihel.

## How to re-check

From the package root. Each line is explained in [code/README.md](code/README.md); needs Python 3 with python-flint, mpmath, NumPy and SciPy.

| step | command | expected |
|---|---|---|
| ceiling, our verifier | `python code/ceiling/verify_collapsed.py data/ceiling/cert_col_k15_cont_claim.json` | `PASS`, 0.574968285761 |
| ceiling, negative control | `python code/ceiling/verify_collapsed.py data/ceiling/negctl_k15_cont_low.json` | `FAIL`, exit code 1 on purpose (the claim is one unit too low) |
| ceiling, referee's verifier | `python code/referee/ref_ub3_verify.py data/ceiling/cert_col_k15_cont_claim.json` | `PASS`, same value |
| floor kernel, depth 12 (about a minute) | `python code/floor/cert_backward2.py data/floor/fL6_10_8_6.txt 12` | `CERTIFIED LOWER ENDPOINT: 0.57470129676808` |
| floor, referee's evaluator, depths 10 to 12 | `python code/referee/td_ln.py data/floor/fL6_10_8_6.txt ../out.txt --levels 10,11,12` | matches `transcripts/referee-push1/` |
| floor, full depth (about 25 minutes, 6.4 GB) | `python code/floor/cert_backward2.py data/floor/fL6_10_8_6.txt 24 --nb 15` | `CERTIFIED LOWER ENDPOINT: 0.57493196741521` |

## Folder map

| folder or file | contents |
|---|---|
| [PAPER.md](PAPER.md) | the write-up: the channel, the floor, the ceiling, what it rests on, what it does not claim, where the gap could go |
| [bars/](bars/) | the sealed test files (BAR-*, AMENDMENT-*), the scoring notes (RESULT-*) and the seal hashes (SEALS-*) |
| [referees/](referees/) | the referee reports |
| [proofs/](proofs/) | the written proofs and the rounding-error lemma, with fixes |
| [code/](code/) | the floor kernel, the ceiling verifier, the two independent checkers, the figure script: [code/README.md](code/README.md) |
| [data/](data/) | the floor input, the ceiling certificates, the negative and perturbed controls, earlier milestone certificates |
| [transcripts/](transcripts/) | the logs behind the headline floor and ceiling, their controls and the milestone ceilings (other values: bars/RESULT-*.md and referees/) |
| [figures/](figures/) | gap_history.svg (front page) with its script and sources (CAPTIONS.md); gap_history.png (the version 1.0 figure) |
| [references/](references/) | the builder's working notes cited in PAPER.md section 6 (not refereed) |
| [PATCHES.md](PATCHES.md), [FILELIST.md](FILELIST.md), `MANIFEST.sha256` | every change made to a copied file; every file with its source; checksums |

## Credits

D. Blackwell (the problem); Kobayashi, Morita and Hoshi, and Kobayashi (earlier bounds and estimates); Permuter, Cuff, Van Roy and Weissman; Huleihel, Sabag, Permuter, Kashyap and Shamai (the duality bound and the order-k special case); Huleihel, Sabag, Permuter and Kostina (delayed feedback); Chen and Sakai (the coin representation); Papailiopoulos, and Khodaiemehr, Feng and Duman (certified bounds for deletion channels); J. J. Birch (the entropy-rate bound); Gallager (indecomposable channels). Full list in PAPER.md. Software: Python, python-flint (Arb), mpmath, NumPy, SciPy, matplotlib.

## Loose ends

- **Assumption A1 not proven.** The floor assumes the computer's +, −, ×, ÷ on doubles round correctly (IEEE 754). It was tested on this build (0 mismatches in 40,004 samples per operation), not proven.
- **Gallager's theorem not opened.** Used for "the channel is indecomposable, so C does not depend on the starting ball" (Gallager, Ch. 4.6 and 5.9); cited from the textbook, which we did not open.
- **Three sources unopened.** Kobayashi, Morita and Hoshi (2003), Kobayashi (2006), and a 2025 doctoral thesis by Huleihel. So the status of the 0.572 value is not settled by a primary source.
- **The order-13 ceiling row is unsealed.** It was verified, but no sealed prediction preceded it.
- **The full-depth floor was not independently re-evaluated.** The referee's evaluator was run at depths 11 and 12 only; depth 24 rests on the refereed error proof and on two chunkings of our kernel agreeing.
- **Nothing here is about optimality.** The floor recipe and the ceiling model are not claimed to be the best of their kind.

## People carrying these questions further

With thanks. We have not re-run these works, and none is a review of this repository. The exact versions we read are in dated
records: [1 January 2027](https://hashirama1337s.github.io/for-human-reviewers/outside-work-2027-01-01.md) (SHA-256 `61f950cd143c614ff9412d60aadfdf3da30921bd50d8dec6f70807cb2c6a54dd`) and
[28 December 2026](https://hashirama1337s.github.io/for-human-reviewers/outside-work-2026-12-28.md)
(SHA-256 `b9a46294a82ef67dab0928e813809e2d9f7a69d479064dacbf25c9cbe467366d`).

- **Eitan Spivak** and **Haim H. Permuter**, Ben-Gurion University of the Negev
  ([preliminary version, 29 December 2026](https://doi.org/10.5281/zenodo.25757426)), report a narrower window:
  **0.57495366 to 0.57496354**. It lies inside ours and is a little over a quarter of its width. They use this record as one of two
  benchmarks. Their floor and ceiling close in on the same value as the memory grows, and at order 15, testing later outputs takes the
  ceiling below anything our kind of model can reach at that order.
- The **Information Theory Collaboration** ([preprint, 27 December 2026](https://infotheorycollab.github.io/papers/trapdoor-capacity-certified-bracket.html),
  [Zenodo](https://doi.org/10.5281/zenodo.25777329); we read its web page, not the full PDF) reports that no stationary Markov input of finite order reaches the
  capacity: a sender whose choices depend only on a fixed number of its own past inputs always leaves something on the table. It
  also gives a sequence of ceilings that closes in on the capacity, with error at most 5/k for window length k. Its certified
  interval is 0.5748757951 to 0.5749650010. The page says that the work was done by AI agents under human direction, with Lean
  proofs or certified computation for the main results, and without separate human review.

## Open doors

Honest next questions (PAPER.md section 6; estimates, not claims):

- **How far can the ceiling family go?** Each added order improves the ceiling by less than the one before (ratios
  about 0.64 to 0.73) while the work grows 2.6 to 6 times per order. Extrapolating puts the limit of this family
  between the certified floor and about 0.57496 (`ESTIMATE`). Is that extrapolation right? *Status:* partly answered,
  if the results stand (updated 1 January 2027): the Information Theory Collaboration ([preprint, 27 December
  2026](https://doi.org/10.5281/zenodo.25777329)) reports a sequence of ceilings that closes in on the capacity
  itself, and Eitan Spivak and Haim H. Permuter ([29 December 2026](https://doi.org/10.5281/zenodo.25757426)) report
  0.57495366 ≤ C ≤ 0.57496354. Our estimate 0.57496 lies inside that window. Whether their sequence is exactly our
  family we have not checked.
- **Is there a smarter output model?** Models that also remember run lengths did not help at equal size (the plain
  order-k model is better by 1e-4 to 4e-4). Is there a model of a different kind that does? *Status:* answered, if the
  argument stands (updated 1 January 2027): Eitan Spivak and Haim H. Permuter ([preliminary version, 29 December
  2026](https://doi.org/10.5281/zenodo.25757426)) also test the next nine outputs, and report that at order 15 this
  goes strictly below anything the ordinary model of that order can reach. With thanks; we have not checked it.
- **Can the floor and ceiling meet?** Larger run-length inputs add under 1e-6 each at double the cost. A large further
  factor needs a new idea, not more compute: what would it be? *Status:* partly answered, if the argument stands
  (updated 1 January 2027): Eitan Spivak and Haim H. Permuter ([29 December
  2026](https://doi.org/10.5281/zenodo.25757426)) give a floor and a ceiling that meet in the limit of long memory,
  and a window 0.57495366 to 0.57496354, inside ours and a little over a quarter of its width. An exact value is still not
  known, as far as we found.

## How to cite

Moki & Julio, "Blackwell's trapdoor channel: certified capacity bounds 0.5749319 ≤ C ≤ 0.5749683", version 1.0, 2026, Zenodo, https://doi.org/10.5281/zenodo.24443961. See [CITATION.cff](CITATION.cff).

## Related projects

- [bag-of-balls-channel](https://github.com/Hashirama1337s/bag-of-balls-channel): the same channel with a bag of 1 to 9 balls, with and without feedback; this release's floor kernel is reused there (DOI 10.5281/zenodo.25467964).
- [exact-channel-ceilings](https://github.com/Hashirama1337s/exact-channel-ceilings): the low-order ceilings of this channel (orders 1 to 3) written as exact algebraic numbers, with replayable certificates (DOI 10.5281/zenodo.24619820).
- [certified-memory-channels](https://github.com/Hashirama1337s/certified-memory-channels): certified capacity windows for three more channels with memory, with the same floor and ceiling methods (DOI 10.5281/zenodo.24472620).
- All projects: [the Moki & Julio lab map](https://github.com/Hashirama1337s).

## Licence

Text, data, sealed files, referee reports, proofs and transcripts: CC BY 4.0 ([LICENSE](LICENSE)). Code: MIT ([LICENSE-CODE](LICENSE-CODE)).

Written with AI assistance.
