class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxx = cur_max = nums[0]
        
        for i in range(1, len(nums)):
            cur_max = max(cur_max + nums[i], nums[i])
            maxx = max(maxx, cur_max)
        
        return maxx