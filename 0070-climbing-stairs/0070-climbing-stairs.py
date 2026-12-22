class Solution:
    def climbStairs(self, n: int) -> int:
        s1 =1
        s2 =1
        r = s2
        for i in range(n-1):
            r = s1+s2
            s1= s2
            s2= r
        return r