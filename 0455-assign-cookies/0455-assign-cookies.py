class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        c = 0 
        g.sort()
        s.sort()
        
        i = 0
        for j in range(len(s)):
            if i>=len(g):
                break
            if s[j]>=g[i]:
                c+=1
                i+=1
        return c
