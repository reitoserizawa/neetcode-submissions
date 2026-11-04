class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        minH = [[grid[0][0], 0, 0]]
        visited = set()

        visited.add((0, 0))
        while minH:
            t, r, c = heapq.heappop(minH)

            if r == N-1 and c == N-1:
                return t
            
            for dr, dc in DIRS:
                nr, nc = dr+r, dc+c
                if (0 <= nr < N and 0 <= nc < N) and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    heapq.heappush(minH, [max(t, grid[nr][nc]), nr, nc])
