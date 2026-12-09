class MinStack:

    def __init__(self):
        self.stack = []#[tuple(val, min_at_that point)]
        self.min_s = float('inf')
        
    def push(self, val: int) -> None:
        self.min_s = min(self.min_s, val)
        self.stack.append((val, self.min_s))
        
    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.min_s = self.stack[-1][1] if self.stack else float('inf')
        
    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]
        return None

    def getMin(self) -> int:
        if self.stack:
            return self.stack[-1][1]
        return None

        
