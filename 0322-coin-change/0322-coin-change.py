class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')]*(amount+1)
        dp[0]= 0
        for amt in range(1,amount+1):
            for c in coins:
                if amt -c >=0:
                    dp[amt]=min(dp[amt], dp[amt-c]+1)
        return dp[-1] if dp[-1]!=float('inf') else -1










        # m = [ float('inf')]*(amount+1)

        # def h(amt):
        #     if amt==0:
        #         return 0
        #     if m[amt]
        #     ans = float('inf')
        #     for c in coins:
        #         if amt - c>=0:
        #             m[amt] = min(m[amt], h(amt-c)+1)
        #     return ans
        # res = h(amount)
        # return res if res!= float('inf') else -1
        

        #BruteForce
        # def h(amt):
        #     if amt==0:
        #         return 0
        #     ans = float('inf')
        #     for c in coins:
        #         if amt - c>=0:
        #             ans = min(ans, h(amt-c)+1)
        #     return ans
        # res = h(amount)
        # return res if res!= float('inf') else -1


        