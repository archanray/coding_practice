import heapq
from collections import Counter, deque
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        count = Counter(tasks)
        max_heap = [(-c, task) for task, c in count.items()]
        heapq.heapify(max_heap)

        time = 0
        schedule = []
        q = deque()
        while max_heap or q:
            print(max_heap)
            print(q)
            time += 1
            if not max_heap:
                time = q[0][2]
            else:
                cnt, task = heapq.heappop(max_heap)
                schedule.append((time, task))
                cnt += 1
                if cnt:
                    q.append((cnt, task, time+n))
            if q and q[0][2] == time:
                cnt, task, _ = q.popleft()
                heapq.heappush(max_heap, (cnt, task))
        # print(schedule)
        return time

tasks = ["A","A","A","A","A","A","B","C","D","E","F","G"]
n = 1
q = Solution()
total_time = q.leastInterval(tasks, n)
print(total_time)
