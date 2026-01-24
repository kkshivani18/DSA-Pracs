from collections import deque
from copy import deepcopy

class Solution:
    def updateMatrix(self, mat):
        rows, cols = len(mat), len(mat[0])
        queue = deque()
        dist = [[float('inf')] * cols for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    queue.append((r, c))
                    dist[r][c] = 0
        
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if dist[nr][nc] > dist[r][c] + 1:
                        dist[nr][nc] = dist[r][c] + 1
                        queue.append((nr, nc))
        return dist


if __name__ == "__main__":
    mat = [
        [0, 0, 0],
        [0, 1, 0],
        [1, 1, 1]
    ]
    sol = Solution()
    result = sol.updateMatrix(mat)

    print("Output matrix:")
    for row in result:
        print(row)

        