#singly linked list
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

node1= Node(5)
node2= Node(10)
node3= Node(7)
node4= Node(8)

node1.next=node2
node2.next=node3
node3.next=node4

print(node1.data)
print(node1.next.data)
print(node2.data)

#doubly linked list
class Node:
    def __init__(self,val):
        self.val=val
        self.prev=None
        self.next=None
n1=Node(1)
n2=Node(2)
n3=Node(3)

n1.next=n2
n2.prev=n1

n2.next=n3
n3.prev=n2