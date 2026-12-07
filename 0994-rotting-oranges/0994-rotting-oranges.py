from heapq import heappush, heappop


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m: int = len(grid)
        n: int = len(grid[0])

        pq = []  # (distance, x, y)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:  # rotten
                    heappush(pq, (0, i, j))

        time_needed: int = 0

        while pq:
            distance, x, y = heappop(pq)

            if grid[x][y] == 1:
                grid[x][y] = 2
                time_needed = max(time_needed, distance)

            # Find valid neighbors and add to queue
            dx: tuple[int, int, int, int] = (-1, 1, 0, 0)
            dy: tuple[int, int, int, int] = (0, 0, -1, 1)

            for i in range(4):
                nx: int = x + dx[i]
                ny: int = y + dy[i]

                if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                    heappush(pq, (distance + 1, nx, ny))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    pass
                elif grid[i][j] == 1:
                    return -1
                elif grid[i][j] == 2:
                    pass
                else:
                    print(f"Unexpected value at grid[{i}][{j}]: {grid[i][j]}")

        return time_needed
