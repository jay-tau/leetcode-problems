class Solution:
    def secondHighest(self, s: str) -> int:
        a: int = -1
        b: int = -1

        for x in s:
            if x.isdigit():
                n: int = int(x)

                if n > a:
                    b = a
                    a = n
                elif a > n > b:
                    b = n
        
        return b