class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        ans = max(left)
        for i in range(n):
            lft = left[i - 1] if i > 0 else 0
            rgt = right[i + 1] if i < n - 1 else 0
            if 0 < i < n - 1 and nums[i + 1] >= nums[i - 1]:
                cur = lft + 1 + rgt
            else:
                cur = max(lft, rgt) + 1
            if cur > ans:
                ans = cur
        return ans