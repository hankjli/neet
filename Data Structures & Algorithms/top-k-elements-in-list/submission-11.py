class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        res = []
        counts = [[] for i in range(len(nums))]
        num_counts = {}

        for num in nums:
            num_counts[num] = num_counts.setdefault(num, 0) + 1

        for num, count in num_counts.items():
            counts[count - 1].append(num)
        
        for i in range(len(counts) - 1, -1, -1):
            if len(res) == k:
                return res
            
            res.extend(counts[i])
        
        return res