class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        import numpy as np
        pred = [0] * n
        for u, v in edges:
            pred[v] |= 1 << u
        size = 1 << n
        masks = np.arange(size, dtype=np.int32)
        pc = np.zeros(size, dtype=np.int8)
        for b in range(n):
            pc += ((masks >> b) & 1).astype(np.int8)
        order = np.argsort(pc, kind="stable")
        counts = np.bincount(pc, minlength=n + 1)
        dp = np.full(size, -1, dtype=np.int64)
        dp[0] = 0
        start = counts[0]
        for k in range(1, n + 1):
            layer = order[start:start + counts[k]].astype(np.int32)
            start += counts[k]
            best = np.full(layer.shape[0], -1, dtype=np.int64)
            for v in range(n):
                bit = 1 << v
                has = (layer & bit) != 0
                ok = has & ((layer & pred[v]) == pred[v])
                idx = np.nonzero(ok)[0]
                if idx.size == 0:
                    continue
                prev = dp[layer[idx] ^ bit]
                val = np.where(prev >= 0, prev + score[v] * k, -1)
                best[idx] = np.maximum(best[idx], val)
            dp[layer] = best
        return int(dp[size - 1])