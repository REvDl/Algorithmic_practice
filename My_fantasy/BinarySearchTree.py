from __future__ import annotations


class Node:
    def __init__(self, value):
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None


class BinarySearchTree:
    def __init__(self):
        self.root: Node | None = None

    def insert(self, val):
        self.root = self._insert(self.root, val)

    def search(self, val):
        return self._search(self.root, val)

    def delete(self, val):
        self.root = self._delete(self.root, val)

    def _insert(self, node: Node | None, val):
        if not node:
            return Node(val)
        if node.value > val:
            node.left = self._insert(node.left, val)
        elif node.value < val:
            node.right = self._insert(node.right, val)
        return node

    def _search(self, node: Node | None, val):
        if not node:
            return None
        if node.value > val:
            return self._search(node.left, val)
        elif node.value < val:
            return self._search(node.right, val)
        return node


    def _delete(self, node: Node | None, val):
        if not node:
            return None
        if node.value > val:
            node.left = self._delete(node.left, val)
        elif node.value < val:
            node.right = self._delete(node.right, val)
        else:
            if not node.right:
                return node.left
            elif not node.left:
                return node.right
            else:
                curr = node.right
                while curr.left:
                    curr = curr.left
                node.value = curr.value
                node.right = self._delete(node.right, curr.value)
        return node


tree = BinarySearchTree()

nums = [50, 30, 70, 20, 40, 60, 80]
for num in nums:
    tree.insert(num)


def inorder(node: Node | None):
    if node:
        inorder(node.left)
        print(node.value)
        inorder(node.right)

inorder(tree.root); print()

tree.delete(20)
inorder(tree.root); print()

tree.delete(30)
inorder(tree.root); print()

tree.delete(50)
inorder(tree.root); print()


bad_tree = Node(10)
bad_tree.left = Node(5)
bad_tree.right = Node(15)
bad_tree.right.left = Node(6)

dup_tree = Node(10)
dup_tree.left = Node(10)

def is_bst(node: Node | None):
    def _is_bst(node: Node | None, min_val, max_val):
        if node:
            if min_val < node.value < max_val:
                return _is_bst(node.left, min_val, node.value) and _is_bst(node.right, node.value, max_val)
            else:
                return False
        return True
    return _is_bst(node, float('-inf'), float('inf'))

print(is_bst(bad_tree))
print(is_bst(dup_tree))


def find_min(node: Node | None):
    if node:
        curr = node
        while curr.left:
            curr = curr.left
        return curr.value

def find_max(node: Node | None):
    if node:
        curr = node
        while curr.right:
            curr = curr.right
        return curr.value


print(find_min(tree.root))
print(find_max(tree.root))


import sys

sys.setrecursionlimit(2000)


def height(node: Node | None):
    if not node:
        return 0
    return 1 + max(height(node.left), height(node.right))


degenerate_tree = BinarySearchTree()

for num in range(1, 1001):
    degenerate_tree.insert(num)


print(height(degenerate_tree.root))
"""
при вставці елементів строго за зростанням кожен новий вузол більше попереднього, 
тому він завжди йде в праву гілку, ліві гілки залишаються порожніми, і дерево вироджується
в лінійний список висотою N = 1000 замість (O(log N))
"""
