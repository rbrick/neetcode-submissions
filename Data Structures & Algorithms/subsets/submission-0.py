class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        cases = []
        def backtrack(case, index):
            cases.append(case) # [], [1]. 
            for i in range(index, len(nums)):
                backtrack(case + [nums[i]], i+1)
        backtrack([], 0)
        return cases