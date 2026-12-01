from functools import cache


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m: int = len(obstacleGrid)
        n: int = len(obstacleGrid[0])

        @cache
        def f(x: int, y: int) -> int:
            if x >= m or y >= n:
                return 0
            if obstacleGrid[x][y] == 1:
                return 0
            if x == m-1 and y == n-1:
                return 1
            
            return f(x+1, y) + f(x, y+1)
        
        return f(0, 0)
            