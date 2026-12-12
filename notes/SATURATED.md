# One saturated center suffices

Let K = 2n−1 ≥ 7, m = n−1 and U = 2^(n−3). Use the weights w(p) and
W of [the paper, §4](../paper/sendov-substitution.pdf).

**Theorem.** If a center has weight at least U then W ≤ 5U. In particular
the weighted bound holds for every configuration on at most ten centers.
If there is a center whose rays lie in a directed interval of five ticks,
the same bound holds regardless of the number of centers.

The proof uses no enumeration. The key step for four ticks is to remove
the apex from the sign test and use betweenness to pair three labels with
one bit.

## Setup

By Theorem 5.2 of the paper a narrow center suffices. Exclude this case.
Then all weights are at most U. Proposition 5.4 handles a center with
only two directions, or all rays in three consecutive ticks. For a
saturated center of weight U, Lemma 5.5 leaves only two possibilities,
treated below.

Choose the distinguished center p and fill every other center to capacity
by Theorem 4.1. Write x for an expanded neighbor, and t(x) for the
direction from p to x. Put the directions of p in the first half by
rotation or reflection as specified below. The order from the cut at 0
has p first. In the rest of this note use Pᵢ(x) for an outgoing edge of
label i from x and Nᵢ(x) for an incoming edge to x, **using only edges
among the neighbors**. At x there is in addition an incoming ray at t(x).

In this chart, if x < y and the label of x → y is i, then

* |t(x) − i| ≥ 2 and t(y) is between t(x) and i, inclusively.
* At any vertex the two signs cannot occur on equal or adjacent labels.
  Labels 0 and K−1 cannot both have the same sign. This includes the
  additional incoming ray.

Whenever all edges of a group use labels in disjoint even-length intervals
with 2r entries in total, the group has at most 2^r members. Pair adjacent
labels in each interval and record the sign at a vertex on each pair,
using either bit if both are absent. Each edge separates its endpoints on
at least its own pair. For an interval ending at K, read K as label 0
with its sign reversed, which works by the endpoint exclusion.

## Three directions

Normalize the two adjacent directions to 0 and 1. The remaining direction
can be taken to be an odd D with 3 ≤ D ≤ K−2, reflecting by i ↦ 1−i
modulo 2K if necessary. Thus every t(x) is 0, 1 or D.

1. Set aside points satisfying P₀ or P₁ or both P₂ and N(K−1), where
   N(K−1) denotes N with index K−1. Each alternative excludes incoming
   rays at 0 and 1, so these points have tag D. Their separating labels
   lie in [2,D−2] and [D+2,K−1]. Both lengths are even and their sum is
   K−5. There are at most U such points.
2. Among the remaining points, those with P₂ lack P₀, P₁, N₂, N₃ and
   N(K−1). Their separating labels lie in [4,K−2], giving at most U.
3. All others lack P₀, P₁ and P₂, giving at most 2U by [3,K−1].

This leaves at most 4U neighbors, as required.

## Four consecutive directions

Suppose t(x) lies in [0,3]. Put

    X = {x with P₂ or P₃},   Y = {x with P₀ or P₁},
    A = {x with P₃ and N(K−1)},   B = {x with P₀ and P₄}.

The sets X and Y are disjoint, since their tags are at most 1 and at
least 2 respectively. Let Z be the remaining neighbors. The tag is 1 on
A and 2 on B.

### If A or B is empty

* X outside A uses only [4,K−2] internally. Its members lack P₀,P₁,N₂,N₃
  and N(K−1). For the last exclusion, P₂ forces tag 0. In the case of
  P₃ use the definition of A. This gives at most U.
* Y outside B uses only [5,K−1]. Its members lack N₀,N₁,P₂,P₃ and P₄.
  Indeed P₁ forces tag 3, and P₀ outside B excludes P₄. This gives at
  most U.
* If B is empty the rest is Z together with A. These points lack P₀,
  P₁ and P₂ and use [3,K−1]. If A is empty the rest is Z together with
  B and lacks P₁,P₂,P₃, so uses [4,K]. Either way this gives at most 2U.

### If both are nonempty

Fix a in A and b in B. Write d(x,y) for the forward label when x < y.

1. **There is no edge of label 2 into a point of tag 2.** Suppose x → y
   is such an edge. Its sender has tag 0, so x < a because tag 1 cannot
   send to tag 0. Also a < y, since the opposite order forces y → a to
   have label 0, excluded by N(K−1) at a. Now d(x,a) ≥ 2, with equality
   excluded by P₃ at a. Also d(a,y) ≥ 3 by the tag of a. Betweenness
   gives d(x,y) ≥ 3, a contradiction.
2. **Every tag-3 point y follows b with d(b,y) ≥ 4.** In the other order
   d(y,b) ≤ 1, excluded by P₀ at b. The asserted bound then follows from
   the two tags.
3. **A label-1 edge ends at tag 2 or 3.** Its sender has tag 3 and so
   follows b by step 2. The label from b to the receiver is at least 1
   by betweenness. Since b has tag 2, that label must be at least 4 and
   the receiver has tag at least 2.
4. **There is no label-3 edge into a tag-3 point y.** Its sender x would
   have tag at most 1. If x < b, the signs P₀ and P₄ at b forbid
   incoming labels 0,1,3,4,5, and step 1 forbids 2. Thus d(x,b) ≥ 6.
   By step 2 and betweenness this gives d(x,y) ≥ 4. If b < x, the tags
   force d(b,x) = 0. Then d(x,y) = 3 would give d(b,y) ≤ 3, again
   impossible.

P₃ requires tag at most 1, so it cannot coexist with N₁ by step 3.
P₁ requires tag 3, so it cannot coexist with N₃ by step 4. Together
with adjacent-sign agreement, **the entire interval [1,3] needs only
one sign bit** on the edges among the neighbors. The labels [4,K]
use (K−3)/2 more bits. We obtain at most 2^((K−1)/2) = 4U neighbors.
Adding p proves the saturated case.

All weights are powers of two, so in the remaining case all weights are
at most U/2. This proves the assertion about ten centers.

## Five consecutive directions at a lighter center

It remains to treat a center of weight at most U/2 with tags in [0,4].
Here n ≥ 5 suffices, since K = 7 is already settled. The following
partition uses only sign exclusions.

* Points with none of P₁,P₂,P₃ separate in [4,K], giving at most 2U.
* Start a group L with all points having P₁. Their tags are 3 or 4,
  so they lack N₀,N₁,N₂,P₃,P₄. Start a group R with all points having
  P₃. Their tags are 0 or 1, so they lack P₀,P₁,N₂,N₃,N₄.
* All as yet unassigned points have P₂, no P₁ or P₃, and tag 0 or 4.
  Add to L those with tag 4 and either P₀ or N(K−1), either of which
  excludes N₀. Add to R those with tag 0 and either P₄ or P₅, either
  of which excludes N₄. The two groups retain their exclusions, so
  both use [5,K−1] and have at most U points each.
* The remaining points lack P₀, P₄, N(K−1) and P₅ by their tags and the
  preceding transfers. They also lack N₁,N₂,N₃ by P₂. The interval
  [6,K−2] gives at most U/2 points.

Thus the neighbor count is at most 9U/2. Including the weight of p gives
5U, as claimed.
