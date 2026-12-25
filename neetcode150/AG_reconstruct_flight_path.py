from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        adj = defaultdict(list)
        for src, dst in sorted(tickets)[::-1]:
            adj[src].append(dst)
        result = []
        def dfs(src):
            while adj[src]:
                dst = adj[src].pop()
                dfs(dst)
            result.append(src)
        
        dfs("JFK")
        return result[::-1]