class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key = lambda a:a[1], reverse = True)
        units=0
        for b,u in boxTypes:
            if truckSize == 0:
                break
            b_taken = min(truckSize,b)
            units+=(b_taken*u)
            truckSize-=b_taken
        return units
