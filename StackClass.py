class Stack:
    def __init__(self, maxsize=0):
        self.stack = []
        self.maxsize = maxsize

    def push(self, data):
        if self.maxsize > 0 and len(self.stack) >= self.maxsize:
            print("Stack Overflow...")
            return
        self.stack.append(data)

    def pop(self):
        if not self.stack:
            print("Stack Underflow...")
            return None
        return self.stack.pop()

    def stackList(self):
        print(self.stack)

    def underflow(self):
        return len(self.stack) == 0

    def overflow(self):
        return self.maxsize > 0 and len(self.stack) == self.maxsize
