class MinStack:

    def __init__(self):
        self.temp = []
        self.mini = []
        
    def push(self, val: int) -> None:
        self.temp.append(val)
        if self.mini:
            self.mini.append(min(val, self.mini[-1]))
        else:
            self.mini.append(val)

    def pop(self) -> None:
        if self.temp:
            self.temp.pop()
            self.mini.pop()
        
    def top(self) -> int:
        return self.temp[-1]
        
    def getMin(self) -> int:
        return self.mini[-1]