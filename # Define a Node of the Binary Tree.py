# Define a Node of the Binary Tree
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# In-order Traversal (Left, Root, Right)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Pre-order Traversal (Root, Left, Right)
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Post-order Traversal (Left, Right, Root)
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Function to calculate height of the tree
def height(root):
    if root is None:
        return -1   # height of empty tree
    else:
        left_height = height(root.left)
        right_height = height(root.right)
        return max(left_height, right_height) + 1


# Main Program
if __name__ == "__main__":
    # Create Binary Tree
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print("In-order Traversal:")
    inorder(root)

    print("\nPre-order Traversal:")
    preorder(root)

    print("\nPost-order Traversal:")
    postorder(root)

    print("\nHeight of the tree:", height(root))
