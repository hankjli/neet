import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        
        self.heap = []
        self.k = k
        for num in nums:
            if len(self.heap) < k:
                heapq.heappush(self.heap, num)
                continue
            
            if num <= self.heap[0]:
                continue
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, num)
        

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
            return self.heap[0]
        if val <= self.heap[0]:
            return self.heap[0]
        else:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
            return self.heap[0]
