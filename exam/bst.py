class Node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None


class bst:
    def __init__(self):
        self.root=None

    def  insert(self,new_node):
        if self.root is None:
            self.root=new_node
            print(new_node.data,end= "  ")
            return
        temp=self.root
        while True:
                    if new_node.data < temp.data:
                        if temp.left is None:
                            temp.left = new_node
                            return
                        temp = temp.left
                    else:
                        if temp.right is None:
                            temp.right = new_node
                            return
                        temp = temp.right
    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def minmax(self):
        if self.root is None:
            print("\n tree is empty:")
            return
        temp=self.root
        while temp.left:
            temp=temp.left
        print("\n min value",temp.data)
        temp=self.root    
        while temp.right:
            temp=temp.right
        print("\n max value",temp.data)    
    def search(self, root, key):

        if root is None:
            return False

        if root.data == key:
            return True

        elif key < root.data:
            return self.search(root.left, key)

        else:
            return self.search(root.right, key)           
b1 = bst()
for val in [100, 10, 450, 4, 65, 300, 500]:
    b1.insert(Node(val))
print("\n ascending order")
b1.inorder(b1.root)

b1.minmax()


result = b1.search(b1.root, 60)

if result:
    print("Key found")
else:
    print("Key not found")



