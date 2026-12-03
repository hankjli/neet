import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heap = []
        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            y = -heapq.heappop(heap)
            x = -heapq.heappop(heap)

            # y should be heavier
            res = y - x
            if res == 0:
                continue
            else:
                heapq.heappush(heap, -res)
        
        return 0 if len(heap) == 0 else -heap[0]