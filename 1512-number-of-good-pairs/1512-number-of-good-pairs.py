class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        '''i = 0
        c = 0
        while i < len(nums):
            j = i+1
            while j < len(nums):
                if nums[i] == nums[j]:
                    c+=1
                j+=1
            i+=1
        return c'''
        c = 0
        for i in range(len(nums)- 1):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j]:
                    c+=1
        return c 

        