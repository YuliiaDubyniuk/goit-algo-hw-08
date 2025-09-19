class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None


def get_height(node):
    """Return node height"""
    if not node:
        return 0
    return node.height


def get_balance(node):
    """Calculate AVL tree balance"""
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    """Rotate nodes to the left"""
    y = z.right
    T2 = y.left

    y.left = z
    z.right = T2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y):
    """Rotate nodes to the right"""
    x = y.left
    T3 = x.right

    x.right = y
    y.left = T3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def insert(root, key):
    """Add node to the tree"""
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    # calculate balance and do rotation if tree is imbalanced
    balance = get_balance(root)

    if balance > 1:
        if key < root.left.key:
            return right_rotate(root)
        else:
            root.left = left_rotate(root.left)
            return right_rotate(root)

    if balance < -1:
        if key > root.right.key:
            return left_rotate(root)
        else:
            root.right = right_rotate(root.right)
            return left_rotate(root)

    return root


def sum_nodes(root):
    """Return sum of all node keys"""
    if not root:
        return 0
    return root.key + sum_nodes(root.left) + sum_nodes(root.right)


if __name__ == "__main__":
    root = None
    keys = [8, 21, 35, 14, 28, 26, -11, -32]

    for key in keys:
        root = insert(root, key)

    # calculate sum of all node values
    total = sum_nodes(root)
    print(f"Sum of all nodes in the AVL tree: {total}")
