class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c = 0
        for stone in stones:
            if stone in jewels:
                c+=1
        return c 
