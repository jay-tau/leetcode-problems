class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        m: int = len(grid)
        n: int = len(grid[0])

        def dfs(x: int, y: int):
            def neighbors(x: int, y: int):
                def is_valid(x: int, y: int) -> bool:
                    return 0 <= x < m and 0 <= y < n and grid[x][y] == '1'
                
                dx = (-1, 1, 0, 0)
                dy = (0, 0, -1, 1)
                
                ans: list[tuple[int]] = []

                for i in range(4):
                    nx: int = x + dx[i]
                    ny: int = y + dy[i]

                    if is_valid(nx, ny):
                        ans.append((nx, ny))
                
                return ans
                
            grid[x][y] = '0'

            # hit all neighbors
            for nx, ny in neighbors(x, y):
                dfs(nx, ny)


        num_islands: int = 0

        for i in range(m):
            for j in range(n):
                x = grid[i][j]
                if x == '0':
                    continue
                # process
                num_islands += 1
                dfs(i, j)
        
        return num_islands