from ZaharPythonLearn.Node import Node

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def add(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = self.head
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self.count += 1

    def get(self, index):
        if index >= self.count:
            raise Exception("Вышли за пределы списка!")
        current_node = self.head
        for _ in range(index):
            current_node = current_node.next_node
        return current_node.value

    def remove_at(self, index):
        if index >= self.count:
            raise Exception("Вышли за пределы списка!")
        before_node = self.head
        for _ in range(index-1):
            before_node = before_node.next_node
        before_node.next_node = before_node.next_node.next_node
        self.count -= 1

    def index(self, value):
        current_node = self.head
        index = -1
        for i in range(self.count):
            if current_node.value == value:
                index = i
                break
            current_node = current_node.next_node
        return index

    def remove(self, value):
        index = self.index(value)
        if index != -1:
            self.remove_at(index)
        else:
            raise Exception("Элемент не найден")
