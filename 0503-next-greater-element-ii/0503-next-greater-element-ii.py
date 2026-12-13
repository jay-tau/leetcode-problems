from collections import deque


class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n: int = len(nums)

        ans: list[int] = [-1] * (n)

        stack: deque[int] = deque()

        for _ in range(2):
            for i in range(n - 1, -1, -1):
                x: int = nums[i]

                while len(stack) > 0 and stack[-1] <= x:
                    stack.pop()

                if i < n:
                    ans[i] = stack[-1] if len(stack) > 0 else -1

                stack.append(x)

        return ans
