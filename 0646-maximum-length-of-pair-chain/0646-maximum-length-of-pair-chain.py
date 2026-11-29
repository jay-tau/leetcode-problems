from pprint import pprint

class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda p: p[1])
        pprint(pairs)

        ans = 0
        current_max = float("-inf")

        for pair in pairs:
            a, b = pair

            if a > current_max:
                current_max = b
                ans += 1
        
        return ans
