from collections import deque


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        m: int = len(nums1)

        stack = deque()
        d = {}

        for x in nums2:
            # Remove smaller elements from stack
            while stack:
                stack_element = stack[-1]
                if stack_element >= x:
                    break

                stack.pop()
                d[stack_element] = x

            # Insert current element into stack
            stack.append(x)

        ans = [-1] * m
        for i, x in enumerate(nums1):
            if x in d:
                ans[i] = d[x]

        return ans
