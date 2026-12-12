# Erdős #504, second band: substitution capacity and partial results

Preprint: [paper/sendov-substitution.pdf](paper/sendov-substitution.pdf) (HTML source: [paper/sendov-substitution.html](paper/sendov-substitution.html))

Sean Hiseman, 3 December 2026; addendum (Section 9) 6 December 2026. **Partial results: the general second band of Sendov's formula remains open.**

## The problem

Let α_N be the infimum, over N-point sets in the plane, of the largest angle formed by three of the points ([Erdős Problem #504](https://www.erdosproblems.com/504), Blumenthal's minimax angle problem).

- **Sendov (1995)** gave a formula for every N. Its lower bound depends on his Lemma 4.1, whose published proof is incomplete.
- **What is still open.** After recent work by others, the lower bound was open exactly in the band 2^(n−1)+2^(n−3) < N ≤ 3·2^(n−2), for n ≥ 6. This work settles n = 6 and, in the addendum, n = 7. The [width-15 computation](notes/WIDTH15.md) settles n = 8. The general problem remains open for n ≥ 9.
- **The reduction.** A Lean-verified discretization reduces that band to a combinatorial bound L(2m+1) ≤ 5·2^(m−2) on direction labelings D(K), with K = 2m+1 = 2n−1.

## Results

| Result | Type |
|---|---|
| L(9) = 20 and **L(11) = 40**, hence **α_N = 5π/6 for 41 ≤ N ≤ 48** (new) | SAT with core-guided refinement, independently re-verified |
| Exact substitution capacity W(S) = Σ_p 2^r(p). The discrete bound is equivalent to a weighted inequality (the content of Sendov's Lemma 4.1), and a minimal counterexample is prime | proof |
| Weighted inequality for every configuration with **at most seven centers**, for every odd K | hand proof up to 5 centers and with a narrow center; finite computations, reduced uniformly in K, for 6 centers and 4 saturated centers |
| N ≤ 5·2^(m−2) + \|DS_c\|/2 for every class c (two Kraft inequalities) | proof |
| A minimal counterexample has at least 8 centers; a weighted straddle bound; a dependency lemma | proof |
| **L(13) = 80**, hence **α_N = 6π/7 for 81 ≤ N ≤ 96** (addendum, new); at K = 15 at most 85 points of grade 3 | grade-by-grade SAT with core-guided refinement (grading by Ezio99), independently re-verified |
| The weighted inequality, grade by grade, for every configuration with **at most seven odd arcs**, at every K and with any number of centers (addendum) | proof, with exact rational LP certificates for e = 2, 3 |
| [One saturated center, at most ten centers, or a star in five consecutive ticks](notes/SATURATED.md) | direct weighted bound using the order and paired signs |
| [**L(15) = 160**, hence **α_N = 7π/8 for 161 ≤ N ≤ 192**](notes/WIDTH15.md) | grade-five bound of 57 by SAT, with all four grades checked |
| [Total weight bound for at most fifteen odd arcs](notes/WIDTH15.md#contraction-at-any-unused-line-class) | contraction at an unused class and the finite results for K ≤ 15 |
| Pairwise (two-center) arguments cannot go further: at nine odd arcs the exact pairwise model allows 21 points at K = 9 (addendum) | exact CP-SAT optimum |
| Natural induction lemmas refuted: Lemma B, S′, Lemma DS, adjacent and all-pairs two-colourings | explicit configurations: D(7) on 7 points, D(9) on 12, D(33) on 165 and 264, D(501) on 1,993,479 |

## Reproducing the computations

The scripts need Python 3. The SAT-based ones also need [python-sat](https://pysathq.github.io/) (`pip install python-sat`). Run everything from `code/`.

| Claim | Command | Time |
|---|---|---|
| L(9) ≤ 20 | `python cegar.py 9 21` and `python verify.py 9 21 cores_9_21.txt` | < 1 s |
| L(11) ≤ 40 | `python cegar.py 11 41` | about 1 min |
| L(11) = 40 is attained | `python cegar.py 11 40` | < 1 s |
| L(11) ≤ 40: independent check that the stored cores are unrealizable | `python verify.py 11 41 cores_11_41.txt` (part 1) | < 1 s |
| L(11) ≤ 40: independent check that no 41-clique avoids the cores | `python verify2.py 11 41 cores_11_41.txt g4:totalizer,mcb:kmtotalizer,cd15:mtotalizer,g3:seqcounter` | about 5 min |
| Five centers with a narrow center (check of the hand proof) | `python five_centers.py` | 1 s |
| 6 centers | `python six_centers.py` | 16 s |
| 4 saturated centers | `python four_stars.py 4` | 4 s |
| Cover numbers on extremal configurations | `python window_transversal.py` (needs ortools) | about 1 min |
| One narrow center, K ≤ 13 (independent check of the hand proof) | `python narrow_words.py 7 9 11 13` (K = 15 also passed in the original run; the rerun was stopped after 25 min. `python narrow15_coloring.py` checks K = 15 in 4 s) | minutes |
| D(33) obstructions | `python substitution_obstructions.py` | 7 s |
| D(501) all-pairs obstruction | `python all_pairs_partition.py` | 2 s |
| Lemma B counterexample | `python lemBexh.py 7 7` (also `ce77.txt`) | < 1 s |
| S′ counterexample | `python lemS2.py 9 12` | about 80 s |
| L(13) ≤ 80, grade by grade | `python verify_graded.py 13 3 50 graded_13_3.txt` and `python verify_graded.py 13 5 17 graded_13_5.txt` | seconds |
| L(13) = 80 is attained | `python graded_blowup.py 35 13` | 1 s |
| K = 15: at most 85 points of grade 3 | `python verify_graded.py 15 3 85 cert_15_3.txt` | hours |
| L(15) = 160, all four grades and the construction | `python verify_15.py` and `python graded_blowup.py 15 15` (tested with python-sat 1.9.dev27) | minutes |
| At most seven odd arcs (Theorem 9.3) | `python verify_cover.py 3` (also `1`, `2`); the certificates come from `python cover_cert.py 3` (needs ortools) | seconds |
| Limit of pairwise arguments | `python cube_pack.py 4` and `python cube_pack.py 5` (needs ortools) | under 1 min |
| Nine odd arcs at K = 9: at most 11 points of grade 3 | `python verify_graded.py 9 3 11 graded_9_3.txt` | 1 s |
| Nine odd arcs at K = 11 (experiments, no verdict yet) | `python real_cegar.py 11 all-5 3` and `python real_cegar.py 11 all-5,6 3` (needs ortools) | hours |
| Axiom footprint of the Lean reduction | `python check_discretization.py OMA_REPO FORMAL_REPO LEAN_EXE` | needs the Lean checkouts |

`verification.log` records the outputs of the reruns made for the preprint, and `verification_addendum.log` those for the addendum. One rerun is not in the table: `verify.py` part 2 at K = 11, a branch-and-bound search with no SAT solver, did not finish within 20 minutes, so part 2 at K = 11 is checked with SAT solvers instead.

## Layout

- `paper/`: the preprint, as HTML and PDF.
- `code/`: verification scripts and data (cores, a counterexample, helper modules).
  - `typed3.py`: supporting experiments.
- `notes/`: working notes with the full arguments. They are a dated log and are kept as written, so some early entries were later corrected or superseded (for example, the reduction is now in Lean). Where they disagree with the preprint, the preprint is authoritative.
  - `ROUND4.md` to `ROUND8.md`, `FOUR_STARS.md`;
  - `ROUND11.md` (L(13) = 80) and `ROUND12.md` (odd arcs, pairwise limit, K = 15), for the addendum;
  - `FINDINGS.md`: the running log, including routes that failed.

## Credits

**Other people's work used here.**
- The geometric reduction and the first-band proof are by dynamicwebpaige: [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) PRs #174901 and #159027.
- The clique idea used in `cegar.py` is due to luizfneves404.
- The grading and the grade-wise conjecture used in the addendum are due to Ezio99: [sendov-second-band](https://github.com/Ezio99/sendov-second-band).

**Public analyses of the gap in Sendov's proof** that informed this work:
- N. Puckett, [blumenthal-angles](https://github.com/NoahPuckett-IO/blumenthal-angles);
- DF-dan, [jsp-000404-sendov-audit](https://github.com/DF-dan/jsp-000404-sendov-audit);
- CollinYuanjieRen;
- jonradoff, [awards#5656](https://github.com/TheJustinSunPrize/awards/issues/5656).

**Related Lean work:**
- hamiltoneyeinc, [erdos504-lean](https://github.com/hamiltoneyeinc/erdos504-lean);
- jerrylijize1224-star, [jsp404-lean-partial](https://github.com/jerrylijize1224-star/jsp404-lean-partial);
- metavert-io, [erdos-504-n33](https://github.com/metavert-io/erdos-504-n33).

**AI disclosure.** The research, computations and drafting were carried out with AI coding agents working in the author's workspace: Claude Code with Anthropic's Claude Opus 5.5, and an OpenAI Codex session. This was part of the lefttosolve.com open-math-agents project. Earlier notes and scripts are in [this gist](https://gist.github.com/SeanHiseman/285e10e8d7a0c6bf62909bc1f3281b73).

**Status.** The proofs in Sections 4–6 of the preprint are not formalized in Lean, and the computer-assisted parts have not been refereed.

## License

- Code: MIT (see `LICENSE`).
- Paper and notes: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Citation

See `CITATION.cff`.
