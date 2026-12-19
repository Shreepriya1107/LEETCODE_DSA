class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for x,y in points:
            d = x**2 + y**2
            heapq.heappush(heap, (d,[x,y]))
        res = []
        for i in range(k):
            d,r = heapq.heappop(heap)
            res.append(r)
        return res
        



        