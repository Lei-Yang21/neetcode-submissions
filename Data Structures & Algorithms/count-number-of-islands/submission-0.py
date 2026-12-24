class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(grid,i,j,n,m):
            if i < 0 or j < 0 or i >= n or j >= m or grid[i][j] == "0":
                return
            grid[i][j] = "0"
            dfs(grid,i+1,j,n,m)
            dfs(grid,i-1,j,n,m)
            dfs(grid,i,j+1,n,m)
            dfs(grid,i,j-1,n,m)
        n = len(grid)
        m = len(grid[0])
        countIsland = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    countIsland += 1
                    dfs(grid,i,j,n,m)
        return countIsland
        