class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = [float('-inf')]


        

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.min_stack.append(min(self.min_stack[-1], val))
        

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
        
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return min(self.stack)
        
