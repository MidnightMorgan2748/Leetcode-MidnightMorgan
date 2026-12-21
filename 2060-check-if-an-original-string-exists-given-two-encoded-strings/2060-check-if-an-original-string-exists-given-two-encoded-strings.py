class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def f(i, j, d):
            if i == n and j == m:
                return d == 0
            if i < n and s1[i].isdigit():
                val = 0
                k = i
                while k < n and s1[k].isdigit() and k - i < 3:
                    val = val * 10 + int(s1[k])
                    if f(k + 1, j, d + val):
                        return True
                    k += 1
                return False
            if j < m and s2[j].isdigit():
                val = 0
                k = j
                while k < m and s2[k].isdigit() and k - j < 3:
                    val = val * 10 + int(s2[k])
                    if f(i, k + 1, d - val):
                        return True
                    k += 1
                return False
            if d > 0:
                return j < m and f(i, j + 1, d - 1)
            if d < 0:
                return i < n and f(i + 1, j, d + 1)
            return i < n and j < m and s1[i] == s2[j] and f(i + 1, j + 1, 0)

        return f(0, 0, 0)