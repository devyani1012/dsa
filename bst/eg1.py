
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert a node
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # 2. Search a node
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True
        elif key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    # 3. Inorder Traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 4. Preorder Traversal
    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # 5. Postorder Traversal
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # 6. Find Minimum
    def find_min(self, root):
        if root is None:
            return None

        while root.left:
            root = root.left

        return root.data

    # 7. Find Maximum
    def find_max(self, root):
        if root is None:
            return None

        while root.right:
            root = root.right

        return root.data

    # 8. Delete a node
    def delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # No left child
            if root.left is None:
                return root.right

            # No right child
            if root.right is None:
                return root.left

            # Two children
            min_value = self.find_min(root.right)
            root.data = min_value
            root.right = self.delete(root.right, min_value)

        return root


# Main Program
tree = BST()

values = [100, 10, 450, 4, 65, 300, 500]

for value in values:
    tree.root = tree.insert(tree.root, value)

print("Inorder Traversal:")
tree.inorder(tree.root)

print("\nPreorder Traversal:")
tree.preorder(tree.root)

print("\nPostorder Traversal:")
tree.postorder(tree.root)

key = 65

if tree.search(tree.root, key):
    print("\n", key, "Found in BST")
else:
    print("\n", key, "Not Found in BST")

print("Minimum Value:", tree.find_min(tree.root))
print("Maximum Value:", tree.find_max(tree.root))

tree.root = tree.delete(tree.root, 10)

print("After Deletion:")
tree.inorder(tree.root)
