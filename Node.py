class Node:
    def __init__(self, value, next_node: "Node"=None):
        self.value = value
        self.next_node = next_node
