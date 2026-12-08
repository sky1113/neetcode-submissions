class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        sub = []

        def dfs(i, subSum):
            if i >= len(nums):
                return
            
            sub.append(nums[i])
            subSum += nums[i]
            if subSum == target:
                res.append(sub.copy())
            
            if subSum < target:
                dfs(i, subSum)
            sub.pop()
            subSum -= nums[i]
            dfs(i+1, subSum)
            
        dfs(0, 0)
        return res
            