class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_abs_1: int = 0
        max_abs_2: int = 0

        for x in nums:
            x_abs: int = abs(x)
            if x_abs > max_abs_1:
                max_abs_2 = max_abs_1
                max_abs_1 = x_abs
            elif x_abs > max_abs_2:
                max_abs_2 = x_abs
        
        print(max_abs_1, max_abs_2)
        return 10**5 * max_abs_1 * max_abs_2