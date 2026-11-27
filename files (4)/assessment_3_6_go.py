"""
Assessment 3.6: DFS Methods in Tree
Name: ALDRED GO

Builds a binary tree from the letters of the first name and last name,
then prints the three DFS traversals: Preorder, Inorder and Postorder.

Run:  python assessment_3_6_go.py
"""

NAME = "ALDRED GO"
LETTERS = [c for c in NAME if c != " "]   # A L D R E D G O


class Node:
    def __init__(self, label):
        self.label = label
        self.left = None
        self.right = None


def build_tree(labels):
    """Fill the tree level by level, left to right (same as Assessment 3.3)."""
    nodes = [Node(x) for x in labels]
    for i, node in enumerate(nodes):
        left, right = 2 * i + 1, 2 * i + 2
        if left < len(nodes):
            node.left = nodes[left]
        if right < len(nodes):
            node.right = nodes[right]
    return nodes[0]


def preorder(node, order=None):
    """Root -> Left -> Right"""
    if order is None:
        order = []
    if node is None:
        return order
    order.append(node.label)
    preorder(node.left, order)
    preorder(node.right, order)
    return order


def inorder(node, order=None):
    """Left -> Root -> Right"""
    if order is None:
        order = []
    if node is None:
        return order
    inorder(node.left, order)
    order.append(node.label)
    inorder(node.right, order)
    return order


def postorder(node, order=None):
    """Left -> Right -> Root"""
    if order is None:
        order = []
    if node is None:
        return order
    postorder(node.left, order)
    postorder(node.right, order)
    order.append(node.label)
    return order


if __name__ == "__main__":
    root = build_tree(LETTERS)
    print("Name     :", NAME)
    print("Preorder :", " - ".join(preorder(root)))
    print("Inorder  :", " - ".join(inorder(root)))
    print("Postorder:", " - ".join(postorder(root)))
