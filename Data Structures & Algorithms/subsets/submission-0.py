from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = []
        subset: List[int] = []

        def dfs(i: int) -> None:
            if i == len(nums):
                res.append(subset.copy())
                return

            # Decision 1: include nums[i]
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()

            # Decision 2: exclude nums[i]
            dfs(i + 1)

        dfs(0)
        return res