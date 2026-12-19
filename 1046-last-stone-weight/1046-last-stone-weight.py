class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones = [-i for i in stones]
        heapq.heapify(stones)
        while stones:
            if len(stones) == 1:
                return -stones[0]
            x = -heapq.heappop(stones)
            y = -heapq.heappop(stones)
            rem = x-y
            if rem:
                heapq.heappush(stones, -rem)
        return -stone[0] if stones else 0