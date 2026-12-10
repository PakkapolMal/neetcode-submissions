class MinStack:

    def __init__(self):
        self.stack = []
        self.min_id = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        try:
            current_min = self.min_id[len(self.min_id) - 1]
        except:
            current_min = val
        if val <= current_min:
            self.min_id.append(val)

    def pop(self) -> None:
        val = self.stack.pop()
        if val == self.min_id[len(self.min_id) - 1]:
            self.min_id.pop()

    def top(self) -> int:
        return self.stack[len(self.stack) - 1]

    def getMin(self) -> int:
        return self.min_id[len(self.min_id) - 1]
