class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [[0] * n for i in range(m)]

        dp[0][0] = grid[0][0]

        for j in range(1,m):
            dp[j][0] = dp[j-1][0] + grid[j][0]

        for k in range(1,n):
            dp[0][k] = dp[0][k-1] + grid[0][k]

        print(dp)
            
        for i in range(1,m):
            for j in range(1,n):
                dp[i][j] = grid[i][j] + min(dp[i-1][j],dp[i][j-1])

        return dp[m-1][n-1]