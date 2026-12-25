class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n, node = len(points), 0
        dist = [float("inf")] * n
        visited = [False] * n
        edges, result = 0, 0

        while edges < n-1:
            visited[node] = True
            next_node = -1

            for i in range(n):
                if visited[i]:
                    continue
                current_distance = (abs(points[i][0] - points[node][0])) + (abs(points[i][1] - points[node][1]))
                dist[i] = min(dist[i], current_distance)
                if next_node == -1 or dist[i] < dist[next_node]:
                    next_node = i
            result += dist[next_node]
            node = next_node
            edges += 1
            
        return result