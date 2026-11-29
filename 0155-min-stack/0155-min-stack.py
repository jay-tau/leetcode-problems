from collections import deque


class MinStack:
    data: deque[int]
    mins: deque[int]

    def __init__(self):
        self.data: list[int] = deque()
        self.mins: list[int] = deque()

    def push(self, value: int) -> None:
        self.data.append(value)
        if self.mins:
            self.mins.append(min(self.mins[-1], value))
        else:
            self.mins.append(value)

    def pop(self) -> None:
        self.data.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.data[-1]

    def getMin(self) -> int:
        return self.mins[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()