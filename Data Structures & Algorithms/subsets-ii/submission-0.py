class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        results = []
        nums.sort()
        def backtrack(subset, start):
            results.append(subset)

            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]: continue
                backtrack(subset+[nums[i]], i+1)

        backtrack([], 0)
        return results