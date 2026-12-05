class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        overlap = []
        remain = []

        for interval in intervals:
            if interval[1] < newInterval[0]:
                result.append(interval)
            elif interval[0] > newInterval[1]:
                remain.append(interval)
            else:
                overlap.append(interval)

        if overlap:
            brand_newInterval = [min(overlap[0][0], newInterval[0]), max(overlap[-1][1], newInterval[1])]
            result.append(brand_newInterval)
        else:
            result.append(newInterval)

        return result + remain