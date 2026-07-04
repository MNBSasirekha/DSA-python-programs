class QueueUsingStack:
    def __init__(self):
        self.st1=[]
        self.st2=[]

    def enqueue(self,item):
        while self.st1:
            self.st2.append(self.st1.pop())
        self.st1.append(item)
        while self.st2:
            self.st1.append(self.st2.pop())

    def pop(self):
        if len(self.st1)==0:
            return "Stack is empty"
        return self.st1.pop()
    
    def peek(self):
        if len(self.st1)==0:
            return "Stack is empty"
        return self.st1[-1]