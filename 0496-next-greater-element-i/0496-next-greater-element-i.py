from collections import deque


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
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

        ans = [d.get(x, -1) for x in nums1]
        # for x in nums1:
        #     ans.append(d.get(x, -1))
        #     # if x in d:
        #     #     ans.append(d[x])
        #     # else:
        #     #     ans.append(-1)

        return ans
