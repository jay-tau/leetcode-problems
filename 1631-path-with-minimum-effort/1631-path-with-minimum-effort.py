from heapq import heappush, heappop


class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m: int = len(heights)
        n: int = len(heights[0])

        visited: list[list[bool]] = [[False] * n for _ in range(m)]
        dists: list[list[int]] = [[0] * n for _ in range(m)]

        pq: list[tuple[int, int, int]] = [(0, 0, 0)]  # (wt, x, y)

        while pq:
            d, x, y = heappop(pq)

            if visited[x][y]:
                continue

            visited[x][y] = True
            if x == m-1 and y == n-1:
                return d

            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if (0 <= nx < m and 0 <= ny < n) and not visited[nx][ny]:
                    neighbor_dist = max(d, abs(heights[nx][ny] - heights[x][y]))
                    heappush(pq, (neighbor_dist, nx, ny))

        return -1
