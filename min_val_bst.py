class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(root, key):
    """Add new node to the tree"""
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root


def get_min_node(node):
    """Return smallest value node"""
    current = node
    while current.left:
        current = current.left
    return current


if __name__ == "__main__":
    # create BST
    root = Node(8)
    root = insert(root, 4)
    root = insert(root, 7)
    root = insert(root, 6)
    root = insert(root, 9)
    root = insert(root, 3)
    root = insert(root, 10)

    # find min value node
    min_node = get_min_node(root).val
    print(
        f"The smallest value node in Binary Search Tree is: {min_node}")
