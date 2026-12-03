class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()
        dirs = [[0,1],[0,-1],[1,0],[-1,0]]

        def dfs(i,j):
            if i<0 or i>=n or j<0 or j>=n or grid[i][j]!=1:
                return
            grid[i][j] = 2
            q.append((i,j))
            for dx,dy in dirs:
                dfs(i+dx, j+dy)


        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1 :
                    dfs(i,j)
                    break
            if len(q)>0:
                break
        
        # print(grid)
        # do bfs
        dist = 0
        while q:
            size = len(q)
            for i in range(size):
                x,y = q.popleft()                
                for dx,dy in dirs:
                    i=x+dx
                    j=y+dy
                    if i<0 or i>=n or j<0 or j>=n or grid[i][j]==2:
                        continue
                    if grid[i][j] == 1:
                        return dist
                    grid[i][j]=2
                    q.append((i,j))
            dist += 1

        return -1







