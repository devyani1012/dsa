class node:
    def __init__(self,value):
        self.data=value
        self.next=None

class stack:
    def __init__(self):
        self.top=None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.top is None:
            print("stack is empty")
        else:
            temp=self.top
            print("pop element is ",temp.data)
            self.top=temp.next
            temp=None

    def peek(self):
        print("element in top is:",self.top.data)

    def count(self):
        temp=self.top
        c=0
        while temp:
            c+=1
            temp=temp.next
        print("total count is:=",c)

    def search(self,key):
        temp=self.top
        pos=1
        while temp:
            if temp.data==key:
                print("data found at given position",pos)
                return
            temp=temp.next
            pos+=1
        print("element not found")


    def print(self):
        temp=self.top
        print("Stack elements...")
        while temp:
            print(temp.data)
            temp=temp.next


s=stack()
s.push(node(10))
s.push(node(20))
s.push(node(30))
s.print()

s.peek()
s.count()
s.pop()
s.search(50)