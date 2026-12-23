from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res: List[int] = []
        dq: deque[int] = deque()

        for right, val in enumerate(nums):
            while dq and nums[dq[-1]] <= val:
                dq.pop()
            dq.append(right)

            if dq[0] <= right - k:
                dq.popleft()

            if right + 1 >= k:
                res.append(nums[dq[0]])

        return res