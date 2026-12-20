class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        pos = 0
        for w in words:
            if s[pos:pos + len(w)] != w:
                return False
            pos += len(w)
            if pos == len(s):
                return True
            if pos > len(s):
                return False
        return False