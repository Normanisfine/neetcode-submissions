class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        cur = []

        def dfs(i):
            if i >= len(nums) or sum(cur) > target:
                return
            cur.append(nums[i])
            if sum(cur) == target:
                res.append(cur.copy())
            dfs(i)
            cur.pop()
            dfs(i+1)
        
        dfs(0)
        return res
        