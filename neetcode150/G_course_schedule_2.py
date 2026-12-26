class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj = [[] for i in range(numCourses)]
        indegree = [0] * numCourses
        for fro, to in prerequisites:
            indegree[fro] += 1
            adj[to].append(fro)
        output = []

        def dfs(node):
            output.append(node)
            indegree[node] -= 1
            for neighbor in adj[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    dfs(neighbor)
        
        for i in range(numCourses):
            if indegree[i] == 0:
                dfs(i)
        
        return output if len(output) == numCourses else []