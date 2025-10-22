class stack():
    def __init__(self, n):
        self.stack = []
        self.n = n
    def push(self, k):
        if len(self.stack) < self.n:
            self.stack.append(k)
            print(self.stack)
        else:
            print("Stack is already full")
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            self.stack.pop(-1)
            print(self.stack)
s = stack(4)
s.push(5)
s.push(3)
s.push(7)
s.push(6)
s.push(1)
s.pop()