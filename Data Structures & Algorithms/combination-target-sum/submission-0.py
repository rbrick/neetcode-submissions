class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        
        def bt(curr_nums, start):
            curr_sum = sum(curr_nums)
            if curr_sum == target: 
                results.append(curr_nums)
                return

            for i in range(start, len(nums)):
                if curr_sum + nums[i] <= target:
                    bt(curr_nums + [nums[i]], i)

        
        bt([], 0)
        return results