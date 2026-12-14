class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        ans = 0

        def count(dp):
            total = 0

            for i in range(1, m):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = 1 + min(
                            dp[i - 1][j - 1],
                            dp[i - 1][j],
                            dp[i - 1][j + 1]
                        )
                        total += dp[i][j] - 1

            return total

        normal = [row[:] for row in grid]
        ans += count(normal)

        inverse = [row[:] for row in grid[::-1]]
        ans += count(inverse)

        return ans        