from collections import deque


class StockSpanner:

    def __init__(self):
        self.stack = deque()
        

    def next(self, price: int) -> int:
        st = self.stack
        res: int = 1


        while st and st[-1][0] <= price:
            x_price, x_days = st[-1]
            
            _, days = st.pop()
            res += days
        
        st.append((price, res))

        return res
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)