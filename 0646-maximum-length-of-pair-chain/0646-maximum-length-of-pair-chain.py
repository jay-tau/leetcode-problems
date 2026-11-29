class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda p: p[1])

        max_chain_len = 0
        current_max = float("-inf")

        for a, b in pairs:
            if a > current_max:
                current_max = b
                max_chain_len += 1

        return max_chain_len
