from functools import cache


class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n: int = len(prices)

        @cache
        def f(day: int, bought: bool) -> int|float:
            if day >= n:
                return 0
            
            res: int = 0
            if not bought:
                res = max(res, -prices[day] + f(day+1, True))
            else:
                res = max(res, +prices[day] - fee + f(day+1, False))
            # continue
            res = max(res, 0 + f(day+1, bought))
            
            return res
        
        return f(0, False)