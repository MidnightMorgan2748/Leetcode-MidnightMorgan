class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        INF = n + 1
        A = [INF] * (m + 1)
        A[0] = 0
        j = 0
        for k in range(m):
            while j < n and t[j] != s[k]:
                j += 1
            if j == n:
                break
            j += 1
            A[k + 1] = j
        B = [-1] * (m + 1)
        B[m] = n
        j = n - 1
        for k in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[k]:
                j -= 1
            if j < 0:
                break
            B[k] = j
            j -= 1
        for k in range(m):
            if A[k] < INF and B[k + 1] >= 0 and A[k] < B[k + 1]:
                return True
        return False