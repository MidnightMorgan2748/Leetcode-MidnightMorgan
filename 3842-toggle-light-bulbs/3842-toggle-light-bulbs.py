class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        st = [0] * 101
        for x in bulbs:
            st[x] ^= 1
        return [i for i in range(101) if st[i]]