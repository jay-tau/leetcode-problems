from functools import cache


class Solution:
    def findLength(self, nums1: list[int], nums2: list[int]) -> int:
        m: int = len(nums1)
        n: int = len(nums2)

        dp: list[list[int]] = [[-1] * n for _ in range(m)]

        def f(i: int, j: int) -> int:
            if i >= m or j >= n:
                return 0

            if dp[i][j] != -1:
                return dp[i][j]

            if nums1[i] == nums2[j]:
                dp[i][j] =  1 + f(i + 1, j + 1)
            else:
                dp[i][j] = 0
            
            return dp[i][j]


        
        # print(dp)

        ans: int = 0
        for i in range(m):
            for j in range(n):
                ans = max(ans, f(i, j))

        return ans
