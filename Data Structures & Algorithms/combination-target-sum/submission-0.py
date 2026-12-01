class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # backtracking
        result = []

        def dfs(i, cur_list, total):
            # found one corrrect combination
            if total == target:
                result.append(cur_list.copy())
                return
            
            # out of bound or exceed target
            if i >= len(nums) or total > target:
                return
            
            cur_list.append(nums[i])             # add cur value
            dfs(i, cur_list, total + nums[i])   # dfs with cur value
            cur_list.pop()                       # remove cur value (skip)
            dfs(i + 1, cur_list, total)         # dfs without cur value

        dfs(0, [], 0)

        return result