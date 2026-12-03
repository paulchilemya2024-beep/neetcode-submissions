class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        N = len(matrix)
        cache: dict[tuple[int,int], int] = {}

        def dfs(r,c):
            if r not in range(N):
                return 0
            if c not in range(N):
                return float('inf')
            if (r,c) in cache:
                return cache[(r,c)]
            res = matrix[r][c] + min(dfs(r+1,c), dfs(r+1,c-1), dfs(r+1,c+1))
            cache[(r,c)] = res 
            return res
        

        res = float('inf')
        for x in range(N):
            res = min(res,dfs(0,x))
        return res
        