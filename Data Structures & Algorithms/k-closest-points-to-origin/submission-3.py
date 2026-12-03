import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []

        for point in points:
            dist = -(point[0]**2 + point[1]**2)**0.5

            if len(heap) < k:
                heapq.heappush(heap, (dist, [point[0], point[1]]))
            elif dist > heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap, (dist, [point[0], point[1]]))
        
        
        res = []
        for point in heap:
            res.append(point[1])
        
        return res