class Solution:
    def rob(self, nums: list[int]) -> int:
        r1 = 0
        r2 = 0
        res = 0
        for i in nums:
            res = max(i+r1, r2)
            r1 = r2
            r2 = res
        return res


        # dp = [0,0]+nums
        # n = len(dp)
        # for i in range(2,n):
        #     dp[i] = max(dp[i]+dp[i-2], dp[i-1])
        # return dp[-1]


        # n = len(nums)
        # m = [-1]*n

        # def h(i):
        #     if i>=len(nums):
        #         return 0
        #     if m[i]!=-1:
        #         return m[i]
        #     m[i]=max(nums[i]+h(i+2), h(i+1))
        #     return m[i]
        # return h(0)
        