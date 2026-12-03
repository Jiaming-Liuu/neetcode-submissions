class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [[-1] * (n + 1) for _ in range(n + 1)]  # 2d array of (n + 1) * (n + 1)

        # dfs returns the maximum number of additional elements we can select, given nums[prev] was selected
        def dfs(i, prev): 
            # if already calculated, return recorded value
            if memo[i][prev + 1] != -1:
                return memo[i][prev + 1]

            if i == n:
                return 0  # reach the 0, no additional elements to select
            
            include = skip = 0

            # if starting fresh or next value is larger, calculate include option
            if prev == -1 or nums[i] > nums[prev]:
                include = 1 + dfs(i + 1, i)

            # calculate skip option
            skip = dfs(i + 1, prev)

            # record result to memo
            memo[i][prev + 1] = max(include, skip)

            return memo[i][prev + 1]
        
        return dfs(0, -1)