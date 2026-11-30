from functools import cache


class Solution:
    def rob(self, nums: list[int]) -> int:
        n: int = len(nums)

        if n == 1:
            return nums[0]

        @cache
        def f(current_idx: int, max_idx: int):
            if current_idx >= max_idx:
                return 0
            return max(
                nums[current_idx] + f(current_idx + 2, max_idx),
                0 + f(current_idx + 1, max_idx),
            )

        return max(f(0, n - 1), f(1, n))
