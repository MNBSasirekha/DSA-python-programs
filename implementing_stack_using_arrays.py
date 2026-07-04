class Stack:
    def __init__(self):
        self.items = []
    def push(self,item):
        self.items.insert(0,item)
    def pop(self):
        if len(self.items)==0:
            return "Stack is empty"
        x = self.items.pop(0)
        return x
    def peek(self):
        if len(self.items)==0:
            return "Stack is empty"
        return self.items[-1]
    def size(self):
        return len(self.items)
    
    def display(self):
        if len(self.items)==0:
            return "Stack is empty"
        return self.items

stack=Stack()
stack.push(5)
stack.push(10)
stack.push(15)
print(f"Stack content = {stack}")
print(f"Popped item = {stack.pop()}")