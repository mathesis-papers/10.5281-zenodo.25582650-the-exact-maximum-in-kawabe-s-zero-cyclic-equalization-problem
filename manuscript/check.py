"""Exact simultaneous insertion costs for small binary words."""
from itertools import combinations_with_replacement, product
from math import comb


def expand(word, positions, bits):
    blocks = list(word)
    for t, bit in zip(positions, bits):
        blocks[t] += bit
    return ''.join(blocks)


def costs(n, pairs, alphabet):
    """First cost at which a common insertion yields a rotation."""
    pending = pairs.copy()
    result = {}
    for cost in range((n - 2)**2 // 4 + 1):
        for positions in combinations_with_replacement(range(n), cost):
            for bits in product(alphabet, repeat=cost):
                words = {z for pair in pending for z in pair}
                output = {z: expand(z, positions, bits) for z in words}
                solved = {(u, v) for u, v in pending if output[v] in output[u]*2}
                for pair in solved:
                    result[pair] = cost
                pending -= solved
                if not pending:
                    return result
    raise AssertionError(next(iter(pending)))


def check_routes(u, v, h):
    """Check the crossing rule at every strongly connected alignment."""
    n, w = len(u), u.count('1')
    height = 0
    levels = []
    for a, b in zip(u, v):
        height += int(a) - int(b)
        levels.append(height)
    cut = levels.index(max(levels))
    stack, pairs = [], []
    for offset in range(1, n+1):
        i = (cut + offset) % n
        if u[i] < v[i]:
            stack.append(i)
        elif u[i] > v[i]:
            pairs.append((stack.pop(), i))
        elif u[i] == '0':
            pairs.append((i, i))
    assert not stack and len(pairs) == n-w

    def labels(z):
        return [(z[:i+1].count('1')-1) % w for i in range(n)]

    head, base = labels(u), labels(v)
    connected = 0
    for r in range(w):
        tail = [(j-r) % w for j in base]
        adj = [[] for _ in range(w)]
        for i, j in zip(tail, head):
            adj[i].append(j)
        dist = []
        for src in range(w):
            row = {src: 0}
            queue = [src]
            for i in queue:
                for j in adj[i]:
                    if j not in row:
                        queue.append(j)
                        row[j] = row[i]+1
            if len(row) != w:
                break
            dist.append(row)
        if len(dist) == w:
            connected += 1
            assert all(dist[head[i]][tail[j]] <= w-h-1 for i, j in pairs)
    assert connected


def check(n):
    words = [''.join(z) for z in product('01', repeat=n)]
    pairs = {(u, v) for u in words for v in words if u.count('1') == v.count('1')}
    assert len(pairs) == comb(2*n, n)
    zero = costs(n, pairs, '0')
    one = costs(n, pairs, '1')
    both = costs(n, pairs, '01') if n <= 6 else None
    bound = (n-2)**2 // 4
    assert max(zero.values()) == max(one.values()) == bound
    assert n + bound == 1 + n*n // 4
    for w in range(n+1):
        p = n-w
        group = [q for q in pairs if q[0].count('1') == w]
        best = {q: min(zero[q], one[q]) for q in group}
        target = max(0, p-1)*max(0, w-1)
        assert max(best.values()) == target
        if both is not None:
            assert all(both[q] <= best[q] for q in group)
            assert max(both[q] for q in group) >= min(p, w)-1
        if min(p, w) < 2:
            assert all(zero[q] == one[q] == 0 for q in group)
            continue
        assert max(zero[q] for q in group) <= max(target, p*(w-2))
        for u, v in group:
            if u == v:
                continue
            height = 0
            levels = []
            common = set()
            for a, b in zip(u, v):
                height += int(a) - int(b)
                levels.append(height)
                if a == b == '1':
                    common.add(height)
            if {min(levels), max(levels)} <= common:
                h = max(levels)-min(levels)
                check_routes(u, v, h)
                assert zero[u, v] <= p*(w-h-1)
                assert zero[u, v] <= p*(w-2)
            else:
                assert zero[u, v] <= target
        if p >= w-1:
            assert max(zero[q] for q in group) == target
        if w >= p-1:
            assert max(one[q] for q in group) == target
        block = '1'*(w-1) + '0'*(p-1)
        witness = ('10'+block, '01'+block)
        assert zero[witness] == one[witness] == target
        a, b = [expand(z, [0]*len(block), block) for z in witness]
        assert b in a*2
    print(f'{n:6} {len(pairs):7} {bound:10} {n+bound:13}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled.')
    print('length   pairs  zero cost  output length')
    for length in range(1, 9):
        check(length)
