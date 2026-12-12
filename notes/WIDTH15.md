# Width fifteen and a contraction at an unused class

This note uses the notation of [the paper, §§2, 4 and 9](../paper/sendov-substitution.pdf).
The two results are

1. **L(15) = 160** by a finite computation. In particular the minimax angle is
   7π/8 for 161 ≤ N ≤ 192 by the geometric reduction and the known upper bound.
2. **W(S) ≤ 5·2^(m−2)** for K = 2m+1 ≥ 5 whenever at most fifteen of the gaps
   between globally occupied line classes have odd lengths. This follows
   from the first result and the smaller widths by a two-tick contraction.
   The contraction itself is independent of the computation.

These are partial results for Erdős #504. The general second band remains open.
The finite parts rely on SAT solvers. There is no Lean certificate for them.

## The finite bound

At each point, extend the set of its outgoing rays to an inclusion-maximal
subset of ℤ/30 avoiding circular distances 14 and 15. These are precisely
the sets enumerated by [maxsets.py](../code/maxsets.py). Each point can be
extended independently. For distinct points their extensions contain opposite
rays at the class of the edge joining them. Thus distinct points have distinct
extensions.

Each such maximal set has grade k equal to 15 minus its cardinality. The
verifier also generates the sets by taking a binary word on the 15 intervals
between consecutive labels, with sign reversed on translating by 15.
At label i, if bits i−1 and i agree, put ray i in the set for a one and ray
i+15 for a zero. A change leaves the class empty. Allow no consecutive
changes, including across the seam. The verifier checks equality of the two
enumerations, uniqueness and exhaustiveness of the four grades.

| k | Ray sets | Upper bound | Obstruction rows | Distinct images | Orbit branches |
|---|---:|---:|---:|---:|---:|
| 1 | 30 | 15 | 0 | 0 | 1 |
| 3 | 550 | 85 | 7 | 310 | 12 |
| 5 | 756 | 57 | 1,850 | 109,980 | 16 |
| 7 | 30 | 3 | 0 | 0 | 1 |

We use the grading of Ezio99 and the method of [Round 11](ROUND11.md).
The seven rows for grade three are the existing [Round 12](ROUND12.md)
certificate. The new bound here is 57 for grade five. The sum is 160.
The equality example is the three-center construction in [graded_blowup.py](../code/graded_blowup.py).
Its three clusters have sizes 64, 64 and 32. The direct check tests every
one of the 669,920 triangles and attains all four grade bounds simultaneously.

### Why a row is forbidden

The files `code/cert_15_3.txt` and `code/cert_15_5.txt` give one row per
obstruction. Integers are bit masks on the 30 rays. For every unordered
pair of entries select exactly one ordered edge x → y of label a < 15,
requiring ray a at x and ray a+15 at y. A path x → y → z of labels a,b
requires |a−b| ≥ 2 and the forward edge x → z with label between a and b.
These are necessary conditions by the cut description of D(K) in §2 of
the paper. The checker builds this formula separately for each row and
requires UNSAT from Glucose4. Thus no row can occur in a configuration.
Rotating or reflecting rays preserves D(15) and gives more forbidden sets.

The grade-five rows were found by searching for large cliques, deleting
unsupported directions on triangles and retaining a small set of vertices
responsible for an empty edge domain. The verification does not depend on
the discovery procedure.

### Why the rows suffice

In a grade, join two ray sets if they have opposite marks somewhere. The
chosen sets form a clique. Consider the earliest dihedral orbit met by a
hypothetical clique exceeding the stated bound b. By symmetry we can fix its
representative and seek at least b additional vertices among its neighbors
outside earlier orbits. Clauses exclude nonedges and complete forbidden
images, taking the representative as already selected.

To speed up the cardinality constraint, a 15-bit assignment on the line
classes covers all ray sets agreeing with it wherever they prescribe a sign.
Each such class is independent, since no two of its members have opposite
rays on the same line. For grade five take the five seeds

    204, 780, 824, 972, 3640

and close them under two-step shifts of the bits, complementing each bit
that crosses the seam. The resulting 63 classes partition the 756 vertices.
Acting on the ray sets by the dihedral symmetries gives four distinct
partitions. A clique of size 58 leaves only five classes empty in each.
For grade three, an 88-assignment cover is supplied in the script. Assign
each vertex to the first class covering it. This gives 60 partitions after
applying symmetries. The covers were found by integer set cover. The
verifier checks independence and coverage directly.

Restrict each partition to the candidate pool. A Boolean variable records
whether any vertex of a class has been chosen. At most one can be chosen
from each class, so every partition needs at least b occupied classes.
For grades one and seven use singletons. A partition with fewer than b
nonempty classes eliminates the branch. For the remaining branches the
checker uses a totalizer cardinality encoding and requires UNSAT from
CaDiCaL. In grade five there are three immediate eliminations and thirteen
UNSAT answers.

### Reproduction

Run from `code/` with Python 3.12 and `python-sat==1.9.dev27` installed.

```sh
python -B verify_15.py
python -B graded_blowup.py 15 15
```

The first command checks the upper bound. The second checks the construction
from the paper. Keep Python assertions enabled for the second command.
For a partial replay, `--grade 5` checks just that grade. Adding
`--orbits 0`, `--orbits 1`, or `--orbits 2 3 4 5 6 7 8 9 10 11 12 13 14 15`
splits the slowest work into separate processes. All three groups are
needed to check grade five in this way.

## Contraction at any unused line class

Write q for the number of odd arcs between cyclically successive **globally**
occupied classes. If at least one class is occupied, q is odd. At a center
v use the local gaps of §4 and write

    r(v) = Σ_g max(0, floor(g/2) − 1),   w(v) = 2^r(v).

The sum of weights is W. Give a singleton the weight 2^m, the number of
points allowed by m independent spare classes. The empty set has weight zero.

**Lemma.** For K ≥ 7 with any globally unused class, there are two D(K−2)
configurations S₀, S₁ with

    W(S) ≤ W(S₀) + W(S₁).

Neither configuration has more odd arcs than S when it has at least two
centers. The two vertex sets can overlap.

**Proof.** Assume at least two centers and rotate so that class 2 is unused.
Work in the cut chart of §2, with labels 0 through K−1. At a vertex the
sign of a label is positive for an edge to a later vertex and negative for
one to an earlier vertex. The signs within each of L = {0,1} and R = {3,4}
are consistent by the gap condition.

Let g be the length of the local gap containing 2. If g is 2 or 3, the
vertex sees both L and R. Put it in S₀ if their signs agree and S₁ otherwise.
If g ≥ 4 put it in both. On each induced configuration keep the order and
apply the nondecreasing relabeling

    0 ↦ 0,   1 ↦ 1,   j ↦ j−2 for j ≥ 3.

Betweenness survives. The new extreme labels come only from the old
extremes, so both endpoint exclusions survive too.

A failure of the gap condition would require the two inner labels, in some
order, to be (0,3), (1,3) or (1,4). By betweenness all three labels lie
either in [0,3] or in [1,4]. In either interval any vertex meeting both L
and R has g ≤ 3, hence has the prescribed sign relation for this group.
Use its L sign as a bit. At a vertex meeting only R infer the L bit by
the same relation, and at one meeting only L use its L sign. Every edge
of the triangle now joins opposite bits, an impossibility. This proves
validity of both configurations.

To compare weights, first project the **full** incident label set at a
vertex, before discarding any neighbors. All gaps except the one containing
2 are unchanged. That gap shrinks by two, disappearing if g = 2. When
g = 2 or 3 the contribution to r remains zero. When g ≥ 4 it drops by
exactly one. Discarding neighbors cannot reduce the number of available
independent spare classes. Thus a vertex put in one group retains at least
its old weight and one put in both retains at least half in each.

The same gap shortening on the global support preserves the number of odd
arcs. Further deleting occupied classes merges consecutive arcs, which
cannot increase that number. This proves the lemma. □

**Corollary.** In any minimal-width counterexample to the weighted bound
every line class occurs. More generally if q ≤ 15, induct on K, using the
known bounds at K = 5, 7, 9, 11, 13 and the calculation above at K = 15.
These bounds apply to W by Theorem 4.1 of the paper. If K > 15 there is
an unused class. Contract and use the induction hypothesis in each group.
The two bounds sum to 5·2^(m−2). This proves the total weight bound, without
a claim about each grade separately at larger widths.

The odd-arc parameter comes from [Round 12, §6](ROUND12.md). This argument
uses the triangle rule to allow the two projected groups to overlap at
all centers with g ≥ 4. The general case with q ≥ 17 remains unresolved.
