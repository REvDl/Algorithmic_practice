from __future__ import annotations


class Node:
    def __init__(self, value):
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None

# easy lvl
node = Node(8)
node.left = Node(3)
node.right = Node(10)

node.left.left = Node(1)
node.left.right = Node(6)

node.right.right = Node(14)


def preorder(node):
    if node:
        print(node.value)
        preorder(node.left)
        preorder(node.right)


def inorder(node):
    if node:
        inorder(node.left)
        print(node.value)
        inorder(node.right)


def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.value)


#preorder(node)
#inorder(node)
#postorder(node)


# medium lvl

from collections import deque

def bfs(root: Node):
    if not root:
        return
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            curr = queue.popleft()
            if curr:
                level.append(curr.value)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
        print(*level)

# bfs(node)


# hard lvl

def height(node: Node):
    if not node:
        return 0
    return 1 + max(height(node.left), height(node.right))


def count_nodes(node: Node):
    if not node:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def count_leaves(node: Node):
    if not node:
        return 0
    if not node.left and not node.right:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


def sum_values(node: Node):
    if not node:
        return 0
    return node.value + sum_values(node.left) + sum_values(node.right)

one_node = Node(5)

cases = [node, None, one_node]
for case in cases:
    print(f"height: {height(case)}")
    print(f"count_nodes: {count_nodes(case)}")
    print(f"count_leaves: {count_leaves(case)}")
    print(f"sum_values: {sum_values(case)}")

