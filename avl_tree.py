# adjusted implementation from https://www.w3schools.com/python/python_dsa_avltrees.asp

class TreeNode:
    def __init__(self, point):
        self.data = point  # (x, y)
        self.left = None
        self.right = None
        self.height = 1


def getHeight(node):
    if not node:
        return 0
    return node.height


def getBalance(node):
    if not node:
        return 0
    return getHeight(node.left) - getHeight(node.right)


def rightRotate(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    y.height = 1 + max(getHeight(y.left), getHeight(y.right))
    x.height = 1 + max(getHeight(x.left), getHeight(x.right))

    return x


def leftRotate(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    x.height = 1 + max(getHeight(x.left), getHeight(x.right))
    y.height = 1 + max(getHeight(y.left), getHeight(y.right))

    return y


def insert(node, point):
    if not node:
        return TreeNode(point)

    # Compare using x-coordinate
    if point[0] < node.data[0]:
        node.left = insert(node.left, point)
    elif point[0] > node.data[0]:
        node.right = insert(node.right, point)
    else:
        return node  # Ignore duplicate x-coordinates

    node.height = 1 + max(getHeight(node.left), getHeight(node.right))
    balance = getBalance(node)

    # Left Left
    if balance > 1 and getBalance(node.left) >= 0:
        return rightRotate(node)

    # Left Right
    if balance > 1 and getBalance(node.left) < 0:
        node.left = leftRotate(node.left)
        return rightRotate(node)

    # Right Right
    if balance < -1 and getBalance(node.right) <= 0:
        return leftRotate(node)

    # Right Left
    if balance < -1 and getBalance(node.right) > 0:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node


def minValueNode(node):
    current = node
    while current.left is not None:
        current = current.left
    return current


def delete(node, point):
    if node is None:
        return node

    if point[0] < node.data[0]:
        node.left = delete(node.left, point)
    elif point[0] > node.data[0]:
        node.right = delete(node.right, point)
    else:
        if node.left is None:
            return node.right
        elif node.right is None:
            return node.left

        successor = minValueNode(node.right)
        node.data = successor.data
        node.right = delete(node.right, successor.data)

    node.height = 1 + max(getHeight(node.left), getHeight(node.right))
    balance = getBalance(node)

    if balance > 1 and getBalance(node.left) >= 0:
        return rightRotate(node)

    if balance > 1 and getBalance(node.left) < 0:
        node.left = leftRotate(node.left)
        return rightRotate(node)

    if balance < -1 and getBalance(node.right) <= 0:
        return leftRotate(node)

    if balance < -1 and getBalance(node.right) > 0:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node


def inOrderTraversal(node):
    result = []

    def traverse(node):
        if node is None:
            return

        traverse(node.left)
        result.append(node.data)
        traverse(node.right)

    traverse(node)
    return result


def getPredecessorSuccessor(root, point):
    predecessor = None
    successor = None
    current = root

    while current:
        if point[0] < current.data[0]:
            successor = current.data
            current = current.left

        elif point[0] > current.data[0]:
            predecessor = current.data
            current = current.right

        else:
            # Found the node

            # Find predecessor in left subtree
            if current.left:
                temp = current.left
                while temp.right:
                    temp = temp.right
                predecessor = temp.data

            # Find successor in right subtree
            if current.right:
                temp = current.right
                while temp.left:
                    temp = temp.left
                successor = temp.data

            break

    return predecessor, successor
