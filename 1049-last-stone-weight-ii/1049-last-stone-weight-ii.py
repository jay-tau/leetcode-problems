from functools import cache


class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        # Can model as a 0-1 knapsack, with target sum(stones) // 2

        n: int = len(stones)
        sum_stones: int = sum(stones)

        @cache
        def f(x: int, target: int) -> int:
            if target == 0:
                return 0
            if x >= n:
                return 0

            res: int = 0
            res = max(res, 0 + f(x + 1, target))  # not-take
            if target >= stones[x]:
                res = max(res, stones[x] + f(x + 1, target - stones[x]))  # take

            return res

        subsequence_sum = f(0, sum_stones // 2)

        return (
            sum_stones - subsequence_sum
        ) - subsequence_sum  # subsequence_sum is always smaller/equal
