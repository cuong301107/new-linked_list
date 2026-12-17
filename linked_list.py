class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.size = None

node_1 = Node(10)
node_2 = Node(20)
node_3 = Node(30)
node_4 = Node(40)

class LinkedList:
    def __init__(self):
        self.head = node_1
        self.tail = node_4
ll = LinkedList()
        
node_1.next = node_2
node_2.next = node_3
node_3.next = node_4

def print_node(self):
    current = self.head
    while current is not None:
        print("giá trị node: ", current.value)
        current = current.next
print_node(ll)

def reverse(self):
    pre = None
    current = self.head
    while current is not None:
        next_node = current.next
        current.next = pre
        pre = current
        current = next_node 
    self.head = pre
reverse(ll)
print("hàm sao khi đảo ngược là: ")
print_node(ll)
        
