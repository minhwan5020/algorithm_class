class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):     
        self.head = None
        self.tail = None

    def insert_first(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def insert_last(self, data2):
        new_node = Node(data2)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def insert_after(self,target,data):
        node = self.head
        while node is not None:
            if node.data == target:
                break
            else:
                node = node.next
        new_node = Node(data)

        new_node.prev = node
        new_node.next = node.next

        if node.next is not None:
            node.next.prev = new_node
        else:
            self.tail = new_node

        node.next = new_node      
    # def insert_after(self, target, data):
    # node = self.head              # 탐색용 변수 (head부터 시작)
    # while node is not None:
    #     if node.data == target:   # target을 찾음
    #         break
    #     node = node.next          # 못 찾았으면 다음 칸으로

    # if node is None:              # 끝까지 못 찾은 경우
    #     return                    # 아무 작업도 안 함

    # new_node = Node(data)         # 새로 넣을 노드 생성

    # new_node.prev = node          # 새 노드의 왼쪽 = target
    # new_node.next = node.next     # 새 노드의 오른쪽 = target의 원래 다음 노드

    # if node.next is not None:     # target이 마지막(tail)이 아니었다면
    #     node.next.prev = new_node # 원래 다음 노드의 왼쪽 = 새 노드  (여기서 prev는 다음노드의 왼쪽 link? 같은 느낌)
    # else:
    #     self.tail = new_node      # target이 tail이었다면, 새 노드가 새 tail

    # node.next = new_node          # target의 오른쪽 = 새 노드

    def delete_first(self):
        if self.head is None:
            return
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

    def delete_last(self):
        if self.tail is None:
            return
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
            
    def delete(self,data):
        node = self.head
        while node is not None:
            if node.data == data:
                break
            node = node.next
        else:
            return

        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
    

    def search(self, data):
        node = self.head
        while node is not None:
            if node.data == data:
                return node
            else:
                node = node.next

    def print_forward(self):
        node = self.head
        while node is not None:
            print(node.data, end=" ")
            node = node.next

    def print_backward(self):
        node = self.tail
        while node is not None:
            print(node.data, end=" ")
            node = node.prev


L = DoublyLinkedList()

L.insert_first(20)
L.insert_first(10)
L.insert_last(30)
L.insert_last(40)

print("Forward: ", end="")
L.print_forward()

print("\nBackward: ", end="")
L.print_backward()

L.insert_after(20,25)

print("\nAfter insert: ", end="")
L.print_forward()


L.delete_first()
L.delete_last()
L.delete(25)

print("\nAffter delete: ", end=" ")
L.print_forward()

node = L.search(30)

if node is not None:
    print("\nFound: ", node.data)
else:
    print("Not found")