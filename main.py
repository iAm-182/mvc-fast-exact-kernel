import os
import sys

sys.setrecursionlimit(10000)

BIT = {1 << i: i for i in range(64)}


def solve_graph(n, adj):
    return n - solve_mask(adj, (1 << n) - 1)


def solve_mask(adj, mask):
    """Maximum independent set size of the induced subgraph on mask."""
    taken = 0
    m = mask
    while True:
        iso = 0
        deg1 = -1
        mm = m
        while mm:
            b = mm & -mm
            v = BIT[b]
            mm ^= b
            d = (adj[v] & m).bit_count()
            if d == 0:
                iso |= b
            elif d == 1 and deg1 < 0:
                deg1 = v
        if iso:
            taken += iso.bit_count()
            m &= ~iso
            continue
        if deg1 >= 0:
            taken += 1
            m &= ~(adj[deg1] | (1 << deg1))
            continue
        break
    if not m:
        return taken
    # Split into connected components.
    lsb = m & -m
    comp = lsb
    frontier = lsb
    while frontier:
        nb = 0
        f = frontier
        while f:
            b = f & -f
            nb |= adj[BIT[b]]
            f ^= b
        frontier = nb & m & ~comp
        comp |= frontier
    if comp != m:
        return taken + solve_mask(adj, comp) + solve_mask(adj, m ^ comp)
    # Relabel 0..cn-1 by degree ascending (complement degree descending).
    verts = []
    c = m
    while c:
        b = c & -c
        verts.append(BIT[b])
        c ^= b
    if len(verts) == 1:
        return taken + 1
    verts.sort(key=lambda v: ((adj[v] & m).bit_count(), v))
    pos = {}
    for i, v in enumerate(verts):
        pos[v] = i
    cn = len(verts)
    ladj = [0] * cn
    for i, v in enumerate(verts):
        mm = 0
        a = adj[v] & m
        while a:
            b = a & -a
            mm |= 1 << pos[BIT[b]]
            a ^= b
        ladj[i] = mm
    bip = bipartite_mis(cn, ladj)
    if bip is not None:
        return taken + bip
    return taken + max_clique_complement(cn, ladj)


def bipartite_mis(n, ladj):
    """If bipartite, return n - (maximum matching size); else None."""
    color = [-1] * n
    color[0] = 0
    stack = [0]
    while stack:
        v = stack.pop()
        a = ladj[v]
        cv = color[v] ^ 1
        while a:
            b = a & -a
            u = BIT[b]
            a ^= b
            if color[u] < 0:
                color[u] = cv
                stack.append(u)
            elif color[u] != cv:
                return None
    match_r = [-1] * n

    def augment(v, seen):
        a = ladj[v]
        while a:
            b = a & -a
            u = BIT[b]
            a ^= b
            if seen[u]:
                continue
            seen[u] = True
            if match_r[u] < 0 or augment(match_r[u], seen):
                match_r[u] = v
                return True
        return False

    matching = 0
    for v in range(n):
        if color[v] == 0 and augment(v, [False] * n):
            matching += 1
    return n - matching


def max_clique_complement(n, ladj):
    """MIS size = maximum clique size of the complement graph (MCQ)."""
    full = (1 << n) - 1
    cadj = [full ^ ladj[i] ^ (1 << i) for i in range(n)]
    closed = [ladj[i] | (1 << i) for i in range(n)]
    # Lower bounds: min-degree greedy and static-order greedy independent sets.
    m = full
    best = 0
    while m:
        bv = -1
        bd = 100
        mm = m
        while mm:
            b = mm & -mm
            v = BIT[b]
            mm ^= b
            d = (ladj[v] & m).bit_count()
            if d < bd:
                bd = d
                bv = v
            if d == 0:
                break
        best += 1
        m &= ~closed[bv]
    m = full
    cnt = 0
    for v in range(n):
        if (m >> v) & 1:
            cnt += 1
            m &= ~closed[v]
    if cnt > best:
        best = cnt
    best_box = [best]

    def expand(rsize, p):
        k = p.bit_count()
        verts = [0] * k
        colors = [0] * k
        idx = 0
        color = 0
        pp = p
        while pp:
            color += 1
            avail = pp
            while avail:
                b = avail & -avail
                v = BIT[b]
                verts[idx] = v
                colors[idx] = color
                idx += 1
                pp ^= b
                avail ^= b
                avail &= ~cadj[v]
        bb = best_box[0]
        for i in range(k - 1, -1, -1):
            if rsize + colors[i] <= bb:
                return
            v = verts[i]
            newp = p & cadj[v]
            if newp:
                expand(rsize + 1, newp)
                bb = best_box[0]
            elif rsize + 1 > bb:
                bb = rsize + 1
                best_box[0] = bb
            p &= ~(1 << v)

    expand(0, full)
    return best_box[0]


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in sorted(os.listdir(indir)):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    with open(os.path.join(indir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    answers = []
    if nums:
        t = nums[0]
        pos = 1
        append = answers.append
        for _ in range(t):
            n = nums[pos]
            m = nums[pos + 1]
            pos += 2
            adj = [0] * n
            for _ in range(m):
                u = nums[pos]
                v = nums[pos + 1]
                pos += 2
                adj[u] |= 1 << v
                adj[v] |= 1 << u
            append(str(solve_graph(n, adj)))
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as fh:
        fh.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()
