from typing import Any, Iterator, Optional 
#Any is for any data
#Iterator for loop
#Optional for containing node or None

class Node:
    __slots__=("val","next") #set slots
    def __init__(self, val: int, next: Optional["Node"]=None)->None: #val in int and next is Opt and returns None
        self.val=val
        self.next=next


class Singly: #new class
    def __init__(self)->None:
        self.head: Optional[Node]= None
        self.tail: Optional[Node]= None

    def append(self, val:int)->None:
        node=Node(val) #sets the val
        if not self.head: #Head is False (None) then it enters if ie first node of the list
            self.head=self.tail=node
            return #next lines will not be executed
        self.tail.next=node
        self.tail=node

    def __iter__(self)->Iterator[int]: #for looping
        curr=self.head 
        while curr:
            yield curr.val #yield because return stops the next lines from executing
            curr=curr.next

    def pop(self)->None:
        curr=self.head
        if not self.head: #Head is False (None)
            return
        if self.head == self.tail: #if only 1 node
            self.head = self.tail = None
            return
        while curr:
            if curr.next==self.tail: #Iterate to reache the last node
                curr.next=None #Dont play with Tail next or val, change only curr
                self.tail=curr #Tail points to 2nd last node
                return
            curr=curr.next

if __name__ == "__main__":
    my_list = Singly()

    raw_input = input("Enter numbers separated by spaces: ")
    for item in raw_input.split():
        my_list.append(int(item))

    print("List after appending:", list(my_list))

    my_list.pop()
    print("List after popping last item:", list(my_list))