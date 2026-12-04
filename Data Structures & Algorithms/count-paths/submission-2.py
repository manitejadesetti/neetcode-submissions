class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = [[-1] * n for _ in range(m)]
        def dfs(row, column):

            if row >= m or column >= n:
                return 0

            if row == m - 1 and column == n - 1:
                return 1

            if memo[row][column] != -1:
                return memo[row][column]

            memo[row][column] = dfs(row + 1, column) + dfs(row, column + 1)

            return memo[row][column]
            

        res = dfs(0, 0)
        return res
            
        