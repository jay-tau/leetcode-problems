class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        s: set[int] = set()
        for u, v in edges:
            if u in s:
                return u
            if v in s:
                return v
            s.add(u)
            s.add(v)
        
        return -1