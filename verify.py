# SPDX-License-Identifier: Apache-2.0
"""Finite diagnostics for the critical path and price-value comparisons.

Runs with CPython 3.10+ and the standard library. Costs use integer arithmetic.
"""
from functools import cache
from itertools import combinations
from random import Random


def check(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def pair(x, y):
    return (x, y) if x < y else (y, x)


def grid(h, w):
    return [(v, v+1) for v in range(h*w) if v % w != w-1] + [
        (v, v+w) for v in range((h-1)*w)]


class Graph:
    def __init__(self, size, edges):
        self.size = size
        self.edges = edges
        self.mask = (1 << size)-1
        self.nb = [[] for _ in range(size)]
        for u, v in edges:
            self.nb[u].append(v)
            self.nb[v].append(u)
        self.items = list(range(size)) + edges
        self.scale = 1 << (len(self.items)+1)

    def prices(self, rng, mode):
        if mode == 0:
            a, b = (-35, 40), (-40, 35)
        elif mode == 1:
            a, b = (75, 90), (1, 15)
        else:
            a, b = (1, 50), (1, 100)
        return {key: self.scale*rng.randint(*(a if type(key) is int else b))+(1 << i)
                for i, key in enumerate(self.items)}

    def solve(self, prices):
        @cache
        def best(mask):
            if not mask:
                return 0, frozenset()
            x = (mask & -mask).bit_length()-1
            rest = mask ^ (1 << x)
            c, m = best(rest)
            options = [(prices[x]+c, m)]
            for y in self.nb[x]:
                if rest & (1 << y):
                    e = pair(x, y)
                    c, m = best(rest ^ (1 << y))
                    options.append((prices[e]+c, m | {e}))
            return min(options, key=lambda a: a[0])
        return best

    def forced(self, prices, best, o):
        mask = self.mask ^ (1 << o)
        a = best(mask)[1]
        options = []
        for y in self.nb[o]:
            c, m = best(mask ^ (1 << y))
            e = pair(o, y)
            options.append((c+prices[e], m | {e}))
        b = min(options, key=lambda a: a[0])[1]
        path, diff = [o], set(a ^ b)
        while diff:
            options = [e for e in diff if path[-1] in e]
            check(len(options) == 1, path, diff)
            edge = options[0]
            diff.remove(edge)
            y = sum(edge)-path[-1]
            check(y not in path, path, y)
            path.append(y)
        return path

    def good(self, prices, path):
        def eligible(x):
            items = [x] + self.nb[x] + [pair(x, y) for y in self.nb[x]]
            return path[0] not in self.nb[x] and all(
                -100*self.scale <= prices[key] <= 105*self.scale for key in items)
        return [i for i in range(1, len(path)-1) if eligible(path[i])]

    def edits(self, prices, best, o):
        path = self.forced(prices, best, o)
        z = {path[-1]: prices[path[-1]]}
        for x, y in reversed(list(zip(path, path[1:]))):
            z[x] = prices[pair(x, y)]-z[y]
        good = self.good(prices, path)
        for j, i in enumerate(good):
            x, y = path[i], path[i-1]
            alt = prices.copy()
            alt[x] = 300*self.scale
            alt[pair(x, y)] = alt[x]+z[y]
            for b in self.nb[x]:
                if b != y:
                    alt[pair(x, b)] = 500*self.scale+(1 << b)
            new_best = self.solve(alt)
            new_path = self.forced(alt, new_best, o)
            check(new_path == path[:i+1], path, new_path)
            check(j-len(self.nb[x]) <= len(self.good(alt, new_path)) <= j)
            new_best.cache_clear()
        return len(path)-1, len(good)

    def deletion(self, best):
        def support(mask, v):
            diff = best(mask)[1] ^ best(mask ^ (1 << v))[1]
            return {v}.union(*(set(e) for e in diff))
        total = both = 0
        for u, v in combinations(range(self.size), 2):
            m = self.mask
            mu, mv = m ^ (1 << u), m ^ (1 << v)
            muv = mu ^ (1 << v)
            delta = best(m)[0]+best(muv)[0]-best(mu)[0]-best(mv)[0]
            lo = support(m, u).isdisjoint(support(m, v))
            hi = support(m, u).isdisjoint(support(mu, v))
            check(not lo or delta <= 0, u, v, delta)
            check(not hi or delta >= 0, u, v, delta)
            if lo and hi:
                check(delta == 0, u, v)
                both += 1
            total += 1
        return total, both

    def shielding(self, best):
        # 3-by-3 box with its center retained. Test all boundary subsets.
        center = 4
        boundary = list(range(4))+list(range(5, 9))
        def value(skip):
            remain = self.mask ^ sum(1 << x for x in skip)
            return best(remain)[0]-best(remain ^ (1 << center))[0]
        low = value([x for x in boundary if x % 2 == 0])
        high = value([x for x in boundary if x % 2])
        for code in range(256):
            cur = value([x for i, x in enumerate(boundary) if code & (1 << i)])
            check(low <= cur <= high, low, cur, high)
        return int(low == high)


def bounded_check():
    """Use scaled positive costs inside (0,150) and K=[1,101]."""
    rng = Random(1528)
    trials = edits = 0
    for h, w in ((3, 3), (3, 4), (1, 16)):
        graph = Graph(h*w, grid(h, w))
        unit = graph.scale
        for _ in range(30):
            cost = graph.prices(rng, 2)
            best = graph.solve(cost)
            for o in range(graph.size):
                trials += 1
                path = graph.forced(cost, best, o)
                z = {path[-1]: cost[path[-1]]}
                for x, y in reversed(list(zip(path, path[1:]))):
                    z[x] = cost[pair(x, y)]-z[y]
                for i in range(1, len(path)-1):
                    x, y = path[i], path[i-1]
                    if o in graph.nb[x] or 2*z[x] < unit:
                        continue
                    alt = cost.copy()
                    alt[x] = z[x]+12*unit
                    alt[pair(x, y)] += 12*unit
                    for j in graph.nb[x]:
                        if j != y:
                            alt[pair(x, j)] = 139*unit+(1 << j)
                    check(0 < min(alt.values()) <= max(alt.values()) < 150*unit)
                    new_best = graph.solve(alt)
                    check(graph.forced(alt, new_best, o) == path[:i+1])
                    new_best.cache_clear()
                    edits += 1
            best.cache_clear()
    print("Bounded support / paths and edits:", trials, edits)



def main():
    bounded_check()
    rng = Random(1529)
    roots = edits = longest = deleted = disjoint = stable = 0
    for h, w, repeats in ((3, 3, 45), (3, 4, 36), (4, 4, 18), (1, 24, 6)):
        graph = Graph(h*w, grid(h, w))
        for step in range(repeats):
            prices = graph.prices(rng, step % 3)
            best = graph.solve(prices)
            for o in range(graph.size):
                length, count = graph.edits(prices, best, o)
                roots += 1
                edits += count
                longest = max(longest, length)
            total, both = graph.deletion(best)
            deleted += total
            disjoint += both
            if (h, w) == (3, 3):
                stable += graph.shielding(best)
            best.cache_clear()
    print("Constrained pairs / prefix edits / longest path:", roots, edits, longest)
    print("Double deletions / disjoint at both corners:", deleted, disjoint)
    print("Boundary subsets / boxes with complete shielding:", 45*256, stable)


if __name__ == "__main__":
    main()
