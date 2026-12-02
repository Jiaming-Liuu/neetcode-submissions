class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxx = nums[0]
        cur_max = cur_min = maxx

        for i in range(1, len(nums)):
            a = cur_max * nums[i]
            b = cur_min * nums[i]

            cur_max = max(a, b, nums[i])
            cur_min = min(a, b, nums[i])

            maxx = max(maxx, cur_max)

        return maxx