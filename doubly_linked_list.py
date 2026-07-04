class Node:
    def __init__(self,val):
        self.val=val
        self.prev=None
        self.next=None

class DoublyLinkedList:
    def __init__(self):
        self.head=None

    def insert_at_beginning(self,val):
        new_node=Node(val)
        if not self.head:
            self.head=new_node
        else:
            new_node.next=self.head
            new_node.prev=new_node
            self.head=new_node

    def insert_at_end(self,val):
        new_node=Node(val)
        if not self.head:
            self.head=new_node
        else:
            curr=self.head
            while curr.next:
                curr=curr.next
            curr.next=new_node
            new_node.prev=curr

    def insert_at_anywhere(self,val,pos):
        new_node=Node(val)
        if not self.head:
            self.head=new_node
        elif pos==0:
            self.insert_at_beginning(val)
            return
        curr=self.head
        count=0
        while curr and count<pos-1:
            curr=curr.next
            count+=1
        if curr is None:
            return
        new_node.next=curr.next
        new_node.prev=curr
        if curr.next:
            curr.next.prev=new_node
        curr.next=new_node

    def delete_at_beginning(self):
        if not self.head:
            print("list is empty")
        elif not self.head.next:
            print("list has only one node")
            self.head=None
        else:
            curr=self.head
            curr=curr.next
            curr.prev=None

    def delete_at_end(self):
        if not self.head:
            print("list is empty")
        elif not self.head.next:
            print("list has only one node")
            self.head=None
        else:
            curr=self.head
            while curr.next:
                curr=curr.next
            curr.prev.next=None
        
    def delete_at_anywhere(self,val,pos):
        if not self.head:
            print("list is empty")
        elif not self.head.next:
            print("list has only one node")
            self.head=None
        elif pos==0:
            self.delete_at_beginning(val)
            return
        else:
            count=0
            curr=self.head
            while curr and count<pos:
                if curr.val==val:
                    curr.next.prev=curr.prev
                    curr.prev.next=curr.next
                curr=curr.next
                count+=1

            



   