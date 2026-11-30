class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        results = []

        candidates.sort() # first sort
        def bt(nums, start):
            curr_sum = sum(nums)
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]: continue
                # don't explore this branch
                if curr_sum + candidates[i] > target: continue
                elif curr_sum + candidates[i] == target:
                    # solution
                    results.append(nums + [candidates[i]])
                    return
                else:
                    bt(nums + [candidates[i]], i+1)
                    
        bt([], 0)
        return results