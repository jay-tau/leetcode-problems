from functools import cache


class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n: int = len(nums)


        @cache
        def f(i: int, sum_so_far: int) -> int:
            if i == n:
                return int(sum_so_far == target)
            
            return f(i+1, sum_so_far + nums[i]) + f(i+1, sum_so_far  - nums[i])
        
        return f(0, 0)