class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_max(a):
            left = [0] * n
            right = [0] * n
            st = []
            for i in range(n):
                while st and a[st[-1]] < a[i]:
                    st.pop()
                left[i] = i - (st[-1] if st else -1)
                st.append(i)
            st = []
            for i in range(n - 1, -1, -1):
                while st and a[st[-1]] <= a[i]:
                    st.pop()
                right[i] = (st[-1] if st else n) - i
                st.append(i)
            return sum(a[i] * left[i] * right[i] for i in range(n))

        return sum_max(nums) + sum_max([-x for x in nums])