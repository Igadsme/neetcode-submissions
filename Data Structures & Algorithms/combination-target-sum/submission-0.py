from typing import List


class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res: List[List[int]] = []
        comb: List[int] = []

        def dfs(i: int, total: int) -> None:
            if total == target:
                res.append(comb.copy())
                return
            if i == len(nums) or total > target:
                return

            # Decision 1: include nums[i] (can reuse nums[i])
            comb.append(nums[i])
            dfs(i, total + nums[i])
            comb.pop()

            # Decision 2: move past nums[i]
            dfs(i + 1, total)

        dfs(0, 0)
        return res