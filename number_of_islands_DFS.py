s1 = [["0","1","0"],["1","0","1"],["0","1","0"]]

s2 = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]

def numIslands(grid):
        islands = 0
        def visit_neighbors(i, j):
            rows = len(grid)
            cols = len(grid[0])
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] == "0":
                   return
            grid[i][j] = "0"
            visit_neighbors(i-1, j)
            visit_neighbors(i+1, j)
            visit_neighbors(i, j-1)
            visit_neighbors(i, j+1)
                
        rows = len(grid)
        cols = len(grid[0])
        for i in range(rows):
                for j in range(cols):
                        if grid[i][j] == "1":
                            islands += 1
                            visit_neighbors(i, j)
        return islands
print(numIslands(s2))



                        
