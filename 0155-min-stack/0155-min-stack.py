class MinStack(object):

    def __init__(self):
       self.stack = [] 
       self.minstack = []

    def push(self, value):
        self.stack.append(value)

        if not self.minstack:
            self.minstack.append(value)
        elif self.minstack[-1] >= value:
            self.minstack.append(value) 

    def pop(self):
        removed = self.stack.pop()

        if removed == self.minstack[-1]:
            self.minstack.pop()

    def top(self):
       return self.stack[-1]
    def getMin(self):
       return self.minstack[-1]