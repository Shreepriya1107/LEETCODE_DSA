class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        i = 0
        j = len(numbers) -1
        while 6:
            temp = numbers[i]+numbers[j]
            if target == temp:
                return[i+1, j+1]
            if temp< target:
                i+=1
            else:
                j-=1

        
        