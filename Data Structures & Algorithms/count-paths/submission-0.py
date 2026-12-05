import math

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        result = math.comb(m + n - 2, m - 1)
        return result
