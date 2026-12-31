class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u, v = edges[0]
        e2: list[int] = edges[1]

        if u in e2:
            return u
        else:
            return v