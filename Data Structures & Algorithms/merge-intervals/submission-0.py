class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sorted_intervals = sorted(intervals)
        merged = [ sorted_intervals[0] ]

        for i in range(1, len(sorted_intervals)):
            # [1,3]->[1,5]
            #  ai, aj -> bi, bj
            # aj < bj
            a, b = merged[-1], sorted_intervals[i]
            overlap = a[1] >= b[0]

            if overlap:
                merged[-1][0] = min(a[0], b[0])
                merged[-1][1] = max(a[1], b[1])
            else:
                merged.append(b)

        return merged