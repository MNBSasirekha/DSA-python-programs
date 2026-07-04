class Queue:
    def __init__(self):
        self.items=[]
    def enqueue(self,item):
        self.items.append(item)
    def dequeue(self):
        if len(self.items)==0:
            return "Queue is empty"
        x=self.items.pop()
        return x
    def peek(self):
        if len(self.items)==0:
            return "Queue is empty"
        return self.items[0]
    def display(self):
        if len(self.items)==0:
            return "Queue is empty"
        return self.items
    
queue=Queue()
queue.enqueue(5)
queue.enqueue(10)
queue.enqueue(15)
print(f"Queue contents: {queue}")
print(f"Poppen item:{queue.dequeue()} ")