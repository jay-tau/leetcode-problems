# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo: int = 1 - 1
        hi: int = n + 1

        while hi - lo > 1:
            mid: int = lo + (hi - lo) // 2

            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid
        
        return lo + 1