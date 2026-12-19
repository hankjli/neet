import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            y = -heapq.heappop(heap)
            x = -heapq.heappop(heap)

            res = y - x
            if res == 0:
                continue
            
            heapq.heappush(heap, -res)
        
        if len(heap) == 0:
            return 0
        else:
            return -heap[0]