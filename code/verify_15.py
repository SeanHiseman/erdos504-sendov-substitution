"""Check D(15) grade bounds 15, 85, 57, 3. Requires python-sat 1.9.dev27.

Run python verify_15.py for the full check. The solver verdicts themselves
are trusted. See notes/WIDTH15.md for the proof and file formats.
"""
from argparse import ArgumentParser
from itertools import combinations, permutations
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical300, Glucose4

from maxsets import maximal_sets

K = 15
MASK = 2**K - 1
HERE = Path(__file__).parent

# An integer set-cover solution. Each signature describes a compatible
# filling of the unoccupied marks of the words it covers. Checked below.
SIGNATURES = [
    12, 48, 51, 60, 224, 195, 207, 243, 248, 384, 899, 783, 831, 975, 992, 995,
    1017, 1536, 1539, 1920, 3599, 3135, 3327, 3855, 3903, 3971, 4047, 4064, 4067,
    4089, 6144, 6147, 6159, 7680, 7683, 8064, 12351, 12543, 13311, 15423, 15615,
    15887, 16191, 16259, 16271, 16353, 16359, 16377, 24579, 24591, 30723, 30735,
    32259, 16638, 17400, 17406, 20472, 20478, 24588, 24632, 24638, 24672, 24824,
    24960, 25056, 26112, 26496, 26592, 28926, 29688, 29694, 30732, 30776, 30782,
    30816, 30968, 31104, 31200, 31998, 32270, 32280, 32318, 32352, 32376, 32646,
    32664, 32670, 32742
]


def twist(w):
    return ((w << 1) & MASK) | (1 - (w >> (K - 1)))


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


def rays(w, grade):
    if not 0 <= w <= MASK:
        raise ValueError("expected a 15-bit word")
    positive = 0
    negative = 0
    for i in range(K):
        prev = (w >> (i - 1)) & 1 if i else 1 - (w >> 14)
        bit = (w >> i) & 1
        if bit == prev:
            if bit:
                positive |= 1 << i
            else:
                negative |= 1 << i
    holes = MASK ^ (positive | negative)
    if holes.bit_count() != grade or holes & ((holes << 1) | (holes >> 14)):
        return None
    return positive | (negative << K)


def opposed(p, q):
    return (p & (q >> K)) | (q & (p >> K))


def obstruction(row):
    """Independently rule out an orientation by ordered-triangle clauses."""
    vertices = range(len(row))
    literals = {}
    top = 0
    with Glucose4() as sat:
        for i, j in permutations(vertices, 2):
            literals[i, j] = {}
            for r in bits(row[i] & (row[j] >> K)):
                top += 1
                literals[i, j][r] = top
        for i, j in combinations(vertices, 2):
            options = [*literals[i,j].values(), *literals[j,i].values()]
            if not options:
                raise ValueError("incompatible pair in row")
            sat.add_clause(options)
            for v, w in combinations(options, 2):
                sat.add_clause([-v, -w])
        for i, j, k in permutations(vertices, 3):
            for a, v in literals[i, j].items():
                for b, w in literals[j, k].items():
                    valid = [z for c, z in literals[i, k].items()
                             if abs(a - b) >= 2 and min(a,b) <= c <= max(a,b)]
                    sat.add_clause([-v, -w, *valid])
        if sat.solve() is not False:
            raise ValueError(f"row admits an assignment: {row}")


def verify_rows(grade, words):
    rows = []
    if grade not in (3, 5):
        return rows
    for line in (HERE / f"cert_15_{grade}.txt").read_text().splitlines():
        row = list(map(int, line.split()))
        if len(set(row)) != len(row) or not all(r in words for r in row):
            raise ValueError("invalid row")
        obstruction(row)
        rows.append(row)
    print(f"Grade {grade}: excluded {len(rows)} rows", flush=True)
    return rows


def assignments(grade):
    if grade == 3:
        return SIGNATURES
    if grade == 5:
        result = set()
        for w in (204, 780, 824, 972, 3640):
            for _ in range(K):
                result.add(w)
                w = twist(twist(w))
        return sorted(result)
    return []


def prepare(grade, all_words):
    words = [r for w in range(2**K) if (r := rays(w, grade)) is not None]
    if set(words) != all_words or len(words) != len(all_words):
        raise ValueError("grade enumeration disagrees with maximal ray sets")
    rows = verify_rows(grade, all_words)
    idx = {w: i for i, w in enumerate(words)}
    edges = [sum(1 << j for j, y in enumerate(words) if opposed(x, y))
             for x in words]
    classes = []
    for s in assignments(grade):
        c = sum(1 << i for i, r in enumerate(words) if not opposed(r, s | ((MASK ^ s) << K)))
        if any(edges[i] & c for i in bits(c)):
            raise ValueError("non-independent class")
        classes.append(c)

    # Rotate or reflect the raw ray chart, maintaining a partition in each image.
    transforms = []
    covers = set()
    cores = set()
    for sign in (1, -1):
        for shift in range(2*K):
            tr = [idx[sum(1 << ((sign*d + shift) % (2*K)) for d in bits(r))]
                  for r in words]
            transforms.append(tr)
            for row in rows:
                cores.add(tuple(sorted(tr[idx[r]] for r in row)))
            if not classes:
                continue
            remaining = (1 << len(words)) - 1
            partition = []
            for c in classes:
                layer = sum(1 << tr[i] for i in bits(c)) & remaining
                if layer:
                    partition.append(layer)
                    remaining ^= layer
            if remaining:
                raise ValueError("uncovered words")
            covers.add(tuple(sorted(partition)))
    if grade in (3, 5) and not covers:
        raise ValueError("missing partitions")
    print(f"Grade {grade}: {len(words)} words, {len(cores)} forbidden images, "
          f"{len(covers)} partitions", flush=True)
    return words, edges, sorted(cores), sorted(covers), transforms


def branch(root, pool, words, edges, cores, covers, bound):
    # The chosen root is in the clique. We need bound more vertices.
    with Cadical300() as sat:
        for i, j in combinations(bits(pool), 2):
            if not (edges[i] >> j) & 1:
                sat.add_clause([-i-1, -j-1])
        for c in cores:
            if all(i == root or ((pool >> i) & 1) for i in c):
                sat.add_clause([-i-1 for i in c if i != root])
        if not covers:
            covers = [[1 << i for i in bits(pool)]]

        # Membership in one class of a partition is an OR of selected words.
        # A clique has at most one word per class, so the additional words
        # require at least as many occupied classes in each partition.
        top = len(words)
        occupancy = {}
        for cover in covers:
            occupied = []
            for original in cover:
                c = pool & original
                if not c:
                    continue
                if c not in occupancy:
                    top += 1
                    occupancy[c] = top
                    sat.add_clause([-top] + [i+1 for i in bits(c)])
                    for i in bits(c):
                        sat.add_clause([-i-1, top])
                occupied.append(occupancy[c])
            if len(occupied) < bound:
                return "color bound"
            enc = CardEnc.atleast(occupied, top_id=top, bound=bound,
                                  encoding=EncType.totalizer)
            sat.append_formula(enc.clauses)
            top = enc.nv
        if sat.solve() is not False:
            raise RuntimeError(f"unresolved branch at {root}")
        return "UNSAT"


def verify(grade, all_words, bound, chosen):
    words, edges, cores, covers, transforms = prepare(grade, all_words)
    remaining = (1 << len(words)) - 1
    count = 0
    for i in sorted(range(len(words)), key=lambda v: edges[v].bit_count()):
        if not (remaining >> i) & 1:
            continue
        pool = remaining & edges[i]
        orbit = sum(1 << w for w in {tr[i] for tr in transforms})
        if orbit & remaining != orbit:
            raise ValueError("partially overlapping orbits")
        remaining ^= orbit
        if chosen is None or count in chosen:
            result = branch(i, pool, words, edges, cores, covers, bound)
            print(f"Grade {grade}, orbit {count}, root {i}: {result}", flush=True)
        count += 1
    if remaining or (chosen is not None and not set(chosen) <= set(range(count))):
        raise ValueError("missing or unknown orbit")
    if chosen is None:
        print(f"Grade {grade} checked, upper bound {bound}.", flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--grade", type=int, choices=[1, 3, 5, 7])
    parser.add_argument("--orbits", type=int, nargs="+", help="subset of one grade")
    args = parser.parse_args()
    if args.orbits and not args.grade:
        parser.error("--orbits needs --grade")
    sets = maximal_sets(K)
    bounds = {1: 15, 3: 85, 5: 57, 7: 3}
    if any(K - s.bit_count() not in bounds for s in sets):
        raise ValueError("unclassified maximal ray set")
    for grade, bound in bounds.items():
        if args.grade is None or args.grade == grade:
            verify(grade, {s for s in sets if K - s.bit_count() == grade}, bound, args.orbits)
    if args.grade is None:
        print(f"All grades checked. L(15) <= {sum(bounds.values())}.")


if __name__ == "__main__":
    main()
