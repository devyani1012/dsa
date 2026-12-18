# create node to create bst-----
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None


# create class bst :
class bst:
    def __init__(self):
        self.root=None


    # insert node
    def insert(self,root,data):
        if root is None:
            return node(data)
        if data<root.data:
            root.left=self.insert(root.left,data) 
        elif data>root.data:
                root.right=self.insert(root.right,data)                   
        return root


# search a node using key
    def search(self,root,key):
        if root is None:
            return False
        if root.data  == key:
            return True
        elif key<root.data:
            return self.search(root.left,key)
        else:
            return self.search(root.left,key)

    # acsending order or inorder
    def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

# # 4. Preorder Traversal
    def preorder(self,root):
        if root:
            print(root.data,end=" ")
            self.preorder(root.left)
            self.preorder(root.right)


    def postorder(self,root):
        if root:
        
                
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end=" ")
    

    def minmax(self,root):
        if root is None:
            return None
        temp=root
        while temp.left:
            temp=temp.left
        print("mini value",temp.data)
        temp=root
        while temp.right:
            temp=temp.right
        print("maxvalue",temp.data)
        return 

    def delete(self,root,key):
        if root is None:
            return None
        # search for a node
        if key<root.data:
            root.left=self.delete(root.left,key)   

        elif key>root.data:
            root.right=self.delete(root.right,key)

        else:

            #case1:no child
            if root.left is None and root.right is None:
                return None

            #case2:only right child
            elif root.left is None:
                return root.right

            #case3:only left child    
            elif root.right is None:
                return root.left

            #case3:two children
            temp=root.right
            while temp.left:
                temp=temp.left

            root.data=temp.data
            root.right=self.delete(root.right,temp.data) 
        return root       





bst1=bst()
values = [100, 10, 450, 4, 65, 300, 500]
for value in values:
    bst1.root = bst1.insert(bst1.root, value)

print("------find key node------")
key=4
if bst1.search(bst1.root, key):
    print("Element Found==",key)
else:
    print("Element Not Found==",key)

print("\n-------postorder-------")
bst1.postorder(bst1.root)

print("\n--------preoder---------")    
bst1.preorder(bst1.root)


print("\n-------node in ascending order-----------")
bst1.inorder(bst1.root)

print("\n-------min and max value---------")
bst1.minmax(bst1.root)


print("\n-------deleting node--------")
bst1.root=bst1.delete(bst1.root,100)
print("100")

print("\n------after deleting-------")
bst1.inorder(bst1.root)
