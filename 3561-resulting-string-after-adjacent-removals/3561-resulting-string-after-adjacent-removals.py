class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for ch in s:
            if st:
                d = abs(ord(ch) - ord(st[-1]))
                if d == 1 or d == 25:
                    st.pop()
                    continue
            st.append(ch)
        return "".join(st)