class node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None

class bst:
    def __init__(self):
        self.root=None
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
            print(new_node.data,end="  ")
            return
        temp=self.root  
        while True:
            if new_node.data<temp.data:
                if temp.left is None:
                    temp.left=new_node
                    return
                temp=temp.left
                if temp.left is None:
                    temp.left=new_node
                    return
                temp=temp.left

    def inorder(self,root):
        if root is None:
            print("stack is empty:")
            return
        else:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)