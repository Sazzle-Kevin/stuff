#### Trees ####


class TreeNode:

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:

    def __init__(self, root_value):
        self.root = TreeNode(root_value)

    def insert_left(self, current_node, new_value):
        new_node = TreeNode(new_value)
        if current_node.left is None:
            current_node.left = new_node
        else:
            new_node.left = current_node.left
            current_node.left = new_node

    def insert_right(self, current_node, new_value):
        new_node = TreeNode(new_value)
        if current_node.right is None:
            current_node.right = new_node
        else:
            new_node.right = current_node.right
            current_node.right = new_node


def count_nodes(node):
    if node is None:
        return 0

    return 1 + count_nodes(node.left) + count_nodes(node.right)


def tree_height(node):
    if node == None:
        return 0

    return 1 + max(tree_height(node.left), tree_height(node.right))


bt = BinaryTree("R")
print("\nBinary Tree: ", bt)

bt.insert_left(bt.root, "A")
bt.insert_right(bt.root, "B")
print("\nInsert A and B: ", bt)

nodeA = bt.root.left
nodeB = bt.root.right
print("\nVariable nodeA: ", nodeA, "\nVariable nodeB: ", nodeB)

bt.insert_left(nodeA, "C")
bt.insert_right(nodeB, "D")
print("\nInsert C and D: ", bt)

bt.insert_left(nodeB, "E")
bt.insert_right(nodeA, "F")
print("\nInsert E and F: ", bt)

print(count_nodes(bt.root))
print(tree_height(bt.root))
