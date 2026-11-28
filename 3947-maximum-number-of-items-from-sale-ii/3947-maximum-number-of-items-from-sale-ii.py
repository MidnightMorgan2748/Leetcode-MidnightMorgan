class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * (n + 1)
        for f, _ in items:
            cnt[f] += 1
        mult = [0] * (n + 1)
        for f in range(1, n + 1):
            for m in range(f, n + 1, f):
                mult[f] += cnt[m]
        mn = min(p for _, p in items)
        order = sorted(range(n), key=lambda i: items[i][1])
        rem = budget
        units = 0
        for i in order:
            f, p = items[i]
            if p >= 2 * mn:
                break
            g = mult[f] - 1
            c = min(g, rem // p)
            rem -= c * p
            units += c
        return 2 * units + rem // mn