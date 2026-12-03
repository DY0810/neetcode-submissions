class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minimum) == 0:
            self.minimum.append([val, 1])
        elif val == self.minimum[-1][0]:
            self.minimum[-1][1] += 1
        elif val < self.minimum[-1][0]:
            self.minimum.append([val, 1])

    def pop(self) -> None:
        if self.stack[-1] == self.minimum[-1][0]:
            self.minimum[-1][1] -= 1
            if self.minimum[-1][1] == 0:
                del self.minimum[-1]
        del self.stack[-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return None if len(self.minimum) == 0 else self.minimum[-1][0]
