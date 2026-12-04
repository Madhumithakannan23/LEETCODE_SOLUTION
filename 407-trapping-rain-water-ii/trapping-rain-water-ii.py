import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        m = len(heightMap)
        n = len(heightMap[0])
        heap = []
        visited = [[False] * n for _ in range(m)]
        water = 0

        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0 or i == m-1 or j == n-1:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True

        while heap:
            h, i, j = heapq.heappop(heap)

            for x, y in [(i+1,j), (i-1,j), (i,j+1), (i,j-1)]:
                if 0 <= x < m and 0 <= y < n and not visited[x][y]:
                    visited[x][y] = True

                    if heightMap[x][y] < h:
                        water += h - heightMap[x][y]

                    heapq.heappush(heap, (max(h, heightMap[x][y]), x, y))

        return water