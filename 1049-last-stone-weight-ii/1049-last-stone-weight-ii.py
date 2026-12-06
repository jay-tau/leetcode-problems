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

            not_take: int = 0 + f(x + 1, target)
            take: int = 0
            if target >= stones[x]:
                take = stones[x] + f(x + 1, target - stones[x])

            return max(take, not_take)

        subsequence_sum = f(0, sum_stones // 2)

        print(subsequence_sum, sum_stones - subsequence_sum)

        return abs((sum_stones - subsequence_sum) - subsequence_sum)
