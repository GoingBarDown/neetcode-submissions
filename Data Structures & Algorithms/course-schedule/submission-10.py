class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adjList[crs].append(pre)
        visited = set()

        def dfs(crs):
            if crs in visited:
                return False
            if adjList[crs] == None:
                return True

            visited.add(crs)
            for pre in adjList[crs]:
                if dfs(pre) == False:
                    return False
            visited.remove(crs)
            adjList[crs] = []
            return True
        
        for c in range(numCourses):
            if dfs(c) == False:
                return False
        return True
        
            


        
        