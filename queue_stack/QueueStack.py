class QueueStack:
    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> int:
        return -1 if not self.stack else self.stack.pop()

    def peek(self) -> int:
        return -1 if not self.stack else self.stack[-1]

    def empty(self) -> bool:
        return not self.stack
