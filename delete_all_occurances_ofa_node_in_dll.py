class Node:
    def __init__(self,val):
        self.val=val
        self.prev=None
        self.next=None

class DoublyLinkedList:
    def __init__(self,head):
        self.head=None
    
    def delete(self,val):
        if self.head.val==val:
            self.head=self.head.next
            self.head.prev=None
        
        curr=self.head
        while curr.next:
            if curr.val==val:
                curr.next.prev=curr.prev
                curr.prev.next=curr.next
            curr=curr.next
        if not curr.next and curr.val==val:
            curr.prev.next=None