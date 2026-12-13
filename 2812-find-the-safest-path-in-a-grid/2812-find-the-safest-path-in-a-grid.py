from collections import deque
from heapq import heappush_max, heappop_max


class Solution:
    def maximumSafenessFactor(self, grid: list[list[int]]) -> int:
        m: int = len(grid)
        n: int = len(grid[0])

        dists: list[list[int]] = [[0] * n for _ in range(m)]
        visited: list[list[bool]] = [[False] * n for _ in range(m)]

        q: deque[tuple[int, int, int]] = deque()  # (dist, x, y)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    q.append((0, i, j))
        
        while q:
            d, x, y = q.popleft()

            if visited[x][y]:
                continue
            
            visited[x][y] = True
            dists[x][y] = d

            for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if (0 <= nx < m and 0 <= ny < n) and not visited[nx][ny]:
                    q.append((d+1, nx, ny))
        
        pq: list[tuple[int, int, int]] = [ (dists[0][0], 0, 0) ]  # (d, x, y)
        visited: list[list[bool]] = [[False] * n for _ in range(m)]

        while pq:
            d, x, y = heappop_max(pq)

            if visited[x][y]:
                continue
            
            visited[x][y] = True
            
            if x == m - 1 and y == n-1:
                return d
            
            for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if (0 <= nx < m and 0 <= ny < n) and not visited[nx][ny]:
                    dist_n = min(d, dists[nx][ny])
                    heappush_max(pq, (dist_n, nx, ny))

        
        return -1