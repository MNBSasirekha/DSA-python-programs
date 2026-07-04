class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class SinglyLinkedList:
    def __init__(self):
        self.head=None
    def append(self,val):
        new_node=Node(val)
        if self.head==None:
            self.head=new_node
        else:
            curr=self.head
            while curr.next is not None:
                curr=curr.next 
            curr.next=new_node

    def traversal(self):
        if self.head==None:
            print("Linked list is empty")
        else:
            curr=self.head
            while curr is not None:
                print(curr.val,end=" ")
                curr=curr.next
            print()

    def insertAtBeginning(self,val):
        new_node=Node(val)
        if self.head==None:
            self.head=new_node
        new_node.next=self.head
        self.head=new_node

    def insertAtSpecificPosition(self,val,position):
        curr=self.head
        prev=None
        new_node=Node(val)
        count=0
        while curr!=None and count<position:
           prev=curr
           curr=curr.next
           count+=1
        prev.next=new_node
        new_node.next=curr
    
    def insertAtEnd(self,val):
        new_node=Node(val)
        curr=self.head
        while curr.next!=None:
            curr=curr.next
        curr.next=new_node      

    def deleteAtBeginning(self):
        temp=self.head
        self.head=self.head.next
        temp.next=None

    def deleteAtAnyPosition(self,val,position):
        prev=None
        curr=self.head
        count=0
        while curr!=None and count<position:
            prev=curr
            curr=curr.next
            count+=1
        prev.next=curr.next
        del curr

    def deleteAtEnd(self):
        prev=None
        curr=self.head
        while curr.next!=None:
            prev=curr
            curr=curr.next
        prev.next=None


        

        


