from collections import deque

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n: int = len(nums)
        l: list[int] = nums * 2

        ans: list[int] = [-1] * (2 * n)

        stack: deque[int] = deque()

        for i in range(2*n-1, -1, -1):
            x: int = l[i]
            
            while len(stack) > 0 and stack[-1] <= x:
                stack.pop()
            
            ans[i] = stack[-1] if len(stack) > 0 else -1

            stack.append(x)
        
        return ans[:n]
            