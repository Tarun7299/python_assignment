
# Program 10: Kth Smallest Element in a BST

from collections import deque

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


def kth_smallest(root, k):
    stack = []
    current = root

    while stack or current:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        k -= 1

        if k == 0:
            return current.val

        current = current.right

    return None


values = input("Enter BST values in level order (use null): ").split()
values = [None if x.lower() == "null" else int(x) for x in values]

k = int(input("Enter k: "))

root = build_tree(values)

if root is None or k < 1:
    print("Invalid tree or k")
else:
    result = kth_smallest(root, k)
    print("Kth Smallest Element:", result)
