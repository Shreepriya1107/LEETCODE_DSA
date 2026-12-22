class Solution:
    def tribonacci(self, n: int) -> int:
        if n<=1:
            return n
        t0=0
        t1=1
        t2=1
        r = t2
        for i in range(n-2):
            r = t0+t1+t2
            t0 = t1
            t1 = t2
            t2 = r
        return r
        '''if n<=1:
            return n
        dp = [-1]*(n+1)
        dp[0]=0
        dp[1]=1
        dp[2]='''
        