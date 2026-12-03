class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cur_index = 0
        cur_list = []

        def dfs(i, cur_list):
            if i >= len(nums):
                return len(cur_list)

            include = skip = 0
            
            if not cur_list or nums[i] > cur_list[-1]:
                cur_list.append(nums[i])
                include = dfs(i + 1, cur_list)
                cur_list.pop()
            
            skip = dfs(i + 1, cur_list)
        
            return max(include, skip)
        
        return dfs(0, [])