from functools import cache


class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n: int = len(prices)

        @cache
        def f(day: int, bought: bool, transactions_left: int) -> int:
            if day >= n or transactions_left <= 0:
                return 0

            res: int = 0
            if bought:
                res = max(res, +prices[day] + f(day + 1, False, transactions_left - 1))
            else:
                res = max(res, -prices[day] + f(day + 1, True, transactions_left))
            res = max(res, 0 + f(day + 1, bought, transactions_left))

            return res

        return f(0, False, k)
