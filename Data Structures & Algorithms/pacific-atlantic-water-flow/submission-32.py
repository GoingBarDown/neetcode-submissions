class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        """water flowing: 1 2 4 2 1
        column flowig: 1
                       2
                       3
                       2
                       1
        legal if starting from the sides seing if value is >=
        If moving from column, move towards center
        if moving from row, move towards center
        """

        ROWS, COLS = len(heights), len(heights[0])
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        pac, atl = set(), set()
        res = []


        def dfs(r, c, visited, prevHeight):
            if (r,c) in visited or min(r,c) < 0 or r == ROWS or c == COLS or heights[r][c] < prevHeight:
                return
            visited.add((r,c))

            dfs(r + 1, c, visited, heights[r][c])
            dfs(r - 1, c, visited, heights[r][c])
            dfs(r, c + 1, visited, heights[r][c])
            dfs(r, c - 1, visited, heights[r][c])
        for r in range(ROWS):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, COLS-1, atl, heights[r][COLS-1])

        for c in range(COLS):
            dfs(0, c, pac, heights[0][c])
            dfs(ROWS-1, c, atl, heights[ROWS-1][c])
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        return res
    