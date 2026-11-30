class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []

        def backtrack(perm, visited):
            if len(perm) == len(nums):
                results.append(perm)
                return
                
            for i in range(len(nums)):
                if i in visited: continue
                
                visited.add(i)
                backtrack(perm + [nums[i]], visited)
                visited.remove(i)
            pass

        
        backtrack([], set())
        return results