from functools import cache

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n: int  = len(coins)


        @cache
        def f(i: int, amount_so_far: int) -> int:
            if i >= n:
                return int(amount_so_far == amount)
            
            if amount_so_far == amount:
                return 1
            elif amount_so_far >= amount:
                return 0
            
            res: int = 0
            if amount_so_far + coins[i] <= amount:
                res += f(i, amount_so_far + coins[i])
            res += f(i + 1, amount_so_far)
            return res
        
        return f(0, 0)