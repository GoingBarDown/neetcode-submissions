class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        islands = 0

        def dfs(r, c):
            if grid[r][c] == "1":
                grid[r][c] = "0"

            for dr, dc in directions:
                row = dr + r
                col = dc + c
                if row >= 0 and col >= 0 and row < ROWS and col < COLS and grid[row][col] == "1":
                    dfs(row, col)


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "0":
                    continue
                if grid[r][c] == "1":
                    dfs(r,c)
                    islands += 1
        return islands




        