class MinStack:
    data: list[int]
    mins: list[int]

    def __init__(self):
        self.data: list[int] = []
        self.mins: list[int] = []

    def push(self, value: int) -> None:
        self.data.append(value)
        if len(self.mins) > 0:
            self.mins.append(min(self.mins[-1], value))
        else:
            self.mins.append(value)

    def pop(self) -> None:
        del self.data[-1]
        del self.mins[-1]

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