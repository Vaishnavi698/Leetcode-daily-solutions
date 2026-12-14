from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_downward(g: List[List[int]]) -> int:
            dp = [[0] * n for _ in range(m)]
            total = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if g[r][c] == 1:
                        if r + 1 < m and c - 1 >= 0 and c + 1 < n:
                            dp[r][c] = 1 + min(
                                dp[r + 1][c - 1],
                                dp[r + 1][c],
                                dp[r + 1][c + 1],
                            )
                        else:
                            dp[r][c] = 1

                        if dp[r][c] > 1:
                            total += dp[r][c] - 1

            return total

        return count_downward(grid) + count_downward(grid[::-1])
