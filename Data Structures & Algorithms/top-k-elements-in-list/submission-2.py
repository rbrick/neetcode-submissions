from heapq import heapify, heappush, heappop
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        heap = []

        for number, v in counter.items():
            heappush(heap, (v, number))
            if len(heap) > k:
                heappop(heap)

        return [ number for _, number in heap ]