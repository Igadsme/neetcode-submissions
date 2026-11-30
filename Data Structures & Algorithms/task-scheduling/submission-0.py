from collections import Counter, deque
import heapq
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_heap = [-cnt for cnt in counts.values()]
        heapq.heapify(max_heap)

        cooldown: deque[tuple[int, int]] = deque()
        time = 0

        while max_heap or cooldown:
            if not max_heap:
                time = cooldown[0][1]

            while cooldown and cooldown[0][1] <= time:
                rem_cnt, _ = cooldown.popleft()
                heapq.heappush(max_heap, -rem_cnt)

            if max_heap:
                time += 1
                rem_cnt = -heapq.heappop(max_heap) - 1
                if rem_cnt > 0:
                    cooldown.append((rem_cnt, time + n))

        return time