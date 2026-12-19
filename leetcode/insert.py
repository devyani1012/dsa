
# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):

    def insertIntoBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """

        # If root is empty, create a new node
        if root is None:
            return TreeNode(val)

        # If value is smaller, go to left subtree
        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)

        # If value is greater, go to right subtree
        else:
            root.right = self.insertIntoBST(root.right, val)

        return root


# Function to display BST using inorder traversal
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)


# Main program
bst = Solution()

# Initially empty BST
root = None

# Create BST
values = [40, 20, 60, 10, 30, 50, 70]

for val in values:
    root = bst.insertIntoBST(root, val)

print("Original BST (Inorder):")
inorder(root)

# Insert new value
val = 25
root = bst.insertIntoBST(root, val)

print("\nBST after inserting", val, ":")
inorder(root)
