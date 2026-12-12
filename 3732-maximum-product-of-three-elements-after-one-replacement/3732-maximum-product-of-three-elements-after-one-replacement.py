class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a = sorted(abs(x) for x in nums)
        return a[-1] * a[-2] * 10**5