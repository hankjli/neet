class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        
        dp1 = [0] * len(nums)
        dp1[0] = 0
        dp1[1] = nums[0]

        for i in range(2, len(dp1)):
            dp1[i] = max(dp1[i - 1], dp1[i - 2] + nums[i - 1])
        
        dp2 = [0] * len(nums)
        dp2[0] = 0
        dp2[1] = nums[1]
        for i in range(2, len(dp2)):
            dp2[i] = max(dp2[i - 1], dp2[i - 2] + nums[i])
        
        return max(dp1[-1], dp2[-1])