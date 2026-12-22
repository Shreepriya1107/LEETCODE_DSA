class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        m = [-1]*n

        def h(i):
            if i>=len(nums):
                return 0
            if m[i]!=-1:
                return m[i]
            m[i]=max(nums[i]+h(i+2), h(i+1))
            return m[i]
        return h(0)
        