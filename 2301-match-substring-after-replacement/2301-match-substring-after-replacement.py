class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        ok = {}
        for a, b in mappings:
            ok.setdefault(a, set()).add(b)
        n, k = len(s), len(sub)
        for i in range(n - k + 1):
            match = True
            for j in range(k):
                c = s[i + j]
                t = sub[j]
                if c != t and c not in ok.get(t, ()):
                    match = False
                    break
            if match:
                return True
        return False