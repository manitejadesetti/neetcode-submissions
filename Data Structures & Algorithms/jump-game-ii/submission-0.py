class Solution:
    def jump(self, nums: List[int]) -> int:
        memo = [-1] * len(nums)
        def dfs(i):

            if i == len(nums) - 1:
                return 0

            if nums[i] == 0:
                return float('inf')
            
            if memo[i] != -1:
                return memo[i]

            end = min(len(nums) - 1, i + nums[i])
            res = float('inf')
            for j in range(i + 1, end + 1):
                val = 1 + dfs(j)
                res = min(val, res)
            memo[i] = res
            return res

        return dfs(0)

        