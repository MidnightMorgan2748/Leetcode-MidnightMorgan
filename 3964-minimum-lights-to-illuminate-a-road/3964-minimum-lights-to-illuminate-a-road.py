class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                d[max(0, i - v)] += 1
                d[min(n - 1, i + v) + 1] -= 1
        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += d[i]
            covered[i] = cur > 0
        count = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                count += 1
                i += 3
        return count