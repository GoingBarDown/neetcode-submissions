class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return True
        
        adj = {i:[] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = set()

        def dfs(node, par):
            if node in visited:
                return False

            visited.add(node)
            for nei in adj[node]:
                if nei == par:
                    continue
                if dfs(nei, node) == False:
                    return False
            return True
        
        return dfs(0, -1) and n == len(visited)

