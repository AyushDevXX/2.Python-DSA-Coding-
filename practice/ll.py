
class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:

    def __init__(self):
        self.head = None

    def traverse(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=("---"))
            temp = temp.next
        print()

    def insert_begin(self, data):
        new_node = Node(data)
        if self.head == None:
            self.head = new_node
        else:
            new_node = new_node
            new_node.next = self.head
            self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node

    def reverse_ll(self):
        current = self.head
        prev = None
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev




ll = LinkedList()
ll.insert_end(12)
ll.insert_end(13)
ll.insert_end(14)
ll.traverse()
ll.insert_begin(8)
ll.insert_begin(7)
ll.insert_begin(6)
ll.traverse()
ll.reverse_ll()
ll.traverse()
