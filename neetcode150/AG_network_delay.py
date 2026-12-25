import heapq
from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for u,v,t in times:
            edges[u].append((v,t))
        min_heap = [(0, k)]
        visited = set()
        total_time = 0
        while min_heap:
            step_time, visited_node = heapq.heappop(min_heap)
            if visited_node in visited:
                continue
            visited.add(visited_node)
            total_time = step_time

            for to_visit, time in edges[visited_node]:
                if to_visit not in visited:
                    heapq.heappush(min_heap, (step_time+time, to_visit))
        return total_time if len(visited) == n else -1

q = Solution()
times = [[1,2,1],[2,3,1],[1,4,4],[3,4,1]]
n = 4
k = 1
print(q.networkDelayTime(times, n, k))

times = [[1,2,1],[2,3,1]]
n = 3
k = 2
print(q.networkDelayTime(times, n, k))