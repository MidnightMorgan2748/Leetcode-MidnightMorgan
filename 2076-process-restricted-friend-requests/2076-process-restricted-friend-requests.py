class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        suka = list(range(n))

        def find(x):
            while suka[x] != x:
                suka[x] = suka[suka[x]]
                x = suka[x]
            return x

        res = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            ok = True
            if ru != rv:
                for x, y in restrictions:
                    rx, ry = find(x), find(y)
                    if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                        ok = False
                        break
                if ok:
                    suka[ru] = rv
            res.append(ok)
        return res