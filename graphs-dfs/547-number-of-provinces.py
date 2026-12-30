class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        n = len(isConnected)
        res = 0
        visited = [False] * n

        def dfs(node):
            visited[node] = True
            for i in range(n):
                if isConnected[node][i] == 1 and not visited[i]:
                    dfs(i)
        
        for j in range(n):
            if not visited[j]:
                dfs(j)
                res += 1
        return res