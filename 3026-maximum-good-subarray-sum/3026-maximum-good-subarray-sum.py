from itertools import accumulate


class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        prefix_sum: list[int] = list(accumulate(nums, initial=0))
        print(prefix_sum)

        d: dict[int, int] = {}  # { value_in_array : smallest_prefix_sum_at_index }

        ans: int | float = float("-inf")

        for i, x in enumerate(nums):  # i is the right frontier
            if x - k in d:
                ans = max(ans, prefix_sum[i + 1] - d[x - k])
            if x + k in d:
                ans = max(ans, prefix_sum[i + 1] - d[x + k])

            if x in d:
                d[x] = min(d[x], prefix_sum[i])
            else:
                d[x] = prefix_sum[i]

        print(ans)
        if ans == float("-inf"):
            ans = 0
        return ans