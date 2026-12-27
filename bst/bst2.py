#1. Insert the following examination scores out of 100 into the BST.  
#45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
class node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None

class scores:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
            print(new_node.data,end=" ")
            return 
        temp=self.root
        while True:
            if new_node.data<temp.data:
                if temp.left is None:
                    temp.left=new_node
                    print(new_node.data,end=" ")
                    return
                temp=temp.left
            else:
                if temp.right is None:
                    temp.right=new_node
                    print(new_node.data,end=" ")
                    return
                temp=temp.right



    def inorder(self,rt):
        if rt is None:
            return None
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

#3. Find the highest and lowest scores.
    def minmax(self):
        temp=self.root
        while temp.left:
            temp=temp.left
        print(" min",temp.data)    
        temp=self.root
        while temp.right:
            temp=temp.right
        print(" max",temp.data)   


    def count_above_50(self,rt):
        if rt is None:
            return 0
        count=0
        if rt.data >50:
            count=1
        count +=self. count_above_50(rt.left)
        count +=self. count_above_50(rt.right) 
        return count               
#5. Search for a particular score. 
    def search(self,rt,key):
        if rt.data==key:
            return True
        elif rt.data <key:
            return  self.search(rt.right, key)
        else :
            return self.search(rt.left,key)
s=scores()
for val in[45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]:
    s.insert(node(val))
print("\n scores n asc order:-")
s.inorder(s.root)
print("\nhighest and lowest score: ")
s.minmax()
#4. Count the number of students scoring above 50. 
print(" count above student scoring 50:")
print(s.count_above_50(s.root))
#5. Search for a particular score. 
key=92
rekey = int(input("Enter score to search: "))

if s.search(s.root, key):
    print("Score found")
else:
    print("Score not found")