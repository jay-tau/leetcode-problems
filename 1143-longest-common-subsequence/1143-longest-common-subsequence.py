from functools import cache

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m: int = len(text1)
        n: int = len(text2)


        @cache
        def f(i: int, j: int) -> int:
            if i >= m or j >= n:
                return 0
            
            if text1[i] == text2[j]:
                return 1 + f(i+1, j+1)
            return max(0 + f(i+1, j),  0+ f(i, j+1))
        

        return f(0, 0)