
class Solution(object):
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            total = 0

            for i in range(1, m):
                for j in range(1, n-1):

                    if grid[i][j] == 1:
                        grid[i][j] = min(
                            grid[i-1][j-1],
                            grid[i-1][j],
                            grid[i-1][j+1]
                        ) + 1

                        total += grid[i][j] - 1

            return total

        return count([row[:] for row in grid]) + count([row[:] for row in grid[::-1]])
