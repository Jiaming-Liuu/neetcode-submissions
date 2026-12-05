class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])

        result = [intervals[0]]
        cur = 0
        for interval in intervals[1:]:
            if interval[0] > result[cur][1]:
                result.append(interval)
                cur += 1
                continue
            
            result[cur][1] = max(interval[1], result[cur][1])
        
        return result