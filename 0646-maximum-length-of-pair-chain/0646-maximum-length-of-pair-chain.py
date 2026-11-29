class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda p: p[1]) # Sort by upper bound of interval

        chain_len = 0
        prev_end = float("-inf")

        for a, b in pairs:
            if a > prev_end:
                prev_end = b
                chain_len += 1

        return chain_len
