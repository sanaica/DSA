from typing import Any, Iterator, Optional 

class Node:
    __slots__ = ("val", "prev", "next") #set slots
    def __init__(self, val: int, prev: Optional["Node"] = None, next: Optional["Node"] = None) -> None: #val in int, next is Opt, prev is Opt and returns None
        self.val=val
        self.val = val
        self.prev = prev
        self.next = next

class Singly: #new class
    def __init__(self)->None:
        self.head: Optional[Node]= None
        self.prev: Optional[Node]= None
        self.tail: Optional[Node]= None
        
    def append(self, val:int)->None:
        node=Node(val) #sets the val
        if not self.head: #Head is False (None) then it enters if ie first node of the list
            self.head=self.tail=node
            return #next lines will not be executed
        node.prev=self.tail #prev points to curr tail
        self.tail.next=node #next will point to new node
        self.tail=node #curr tail will be new node

    def __iter__(self)->Iterator[int]: #for looping
        curr=self.head 
        while curr:
            yield curr.val #yield because return stops the next lines from executing
            curr=curr.next

    def pop(self) -> None:
        if not self.head: #Head is False (None)
            return
        if self.head == self.tail: #if only 1 node
            self.head = self.tail = None
            return
        self.tail = self.tail.prev #Tail points to prev
        self.tail.next = None #next is None
        
if __name__ == "__main__":
    my_list = Singly()

    raw_input = input("Enter numbers separated by spaces: ")
    for item in raw_input.split():
        my_list.append(int(item))

    print("List after appending:", list(my_list))

    my_list.pop()
    print("List after popping last item:", list(my_list))