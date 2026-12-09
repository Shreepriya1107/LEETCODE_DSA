class Solution:
    def maxArea(self, height: list[int]) -> int:
        cap = 0
        '''for i in range(len(height)-1):
            for j in range(i+1, len(height)):
                h = min(height[i], height[j])
                w = j -i
                cap = max(cap, h*w)
        return cap'''
        i = 0 
        j = len(height)-1
        while i<j:
            h = min(height[i], height[j])
            w = j -i
            cap = max(cap, h*w)
            if height[i]<height[j]:
                i+=1
            else:
                j-=1
        return cap




                
        