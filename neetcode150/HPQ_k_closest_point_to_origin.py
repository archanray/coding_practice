import heapq
class Solution:
    def dist(self, x1, y1, x2, y2):
        return (x1 - x2)**2 + (y1-y2)**2 # square root doesnt matter
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        min_heap = []
        for pts in points:
            heapq.heappush(min_heap, (self.dist(pts[0], pts[1], 0, 0), pts))
        
        outputs = []
        for _ in range(k):
            outputs.append(min_heap[0][-1])
            heapq.heappop(min_heap)
        return outputs

q = Solution()
points = [[0,2],[2,0],[2,2]]
k = 2
print(q.kClosest(points, k))