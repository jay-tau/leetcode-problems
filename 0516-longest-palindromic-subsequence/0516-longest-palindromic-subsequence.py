from functools import cache

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n: int = len(s)


        @cache
        def f(l: int, r: int) -> int:
            if l > r:
                return 0
            if l == r:
                return 1
            
            if s[l] == s[r]:
                return 2 + f(l+1, r-1)
            return max(f(l+1, r), f(l, r-1))

        
        return f(0, n-1)