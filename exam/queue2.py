#Create a Node class to store customer ID.
class node :
    def __init__(self,customerid):
        self.customerid=customerid
        self.next=None

#Create a Queue class with front and rear.

class customer:
    def __init__(self):
        self.front=None
        self.rear=None
#Add a customer to the queue (Enqueue).

    def enqueue(self,new_node):
        if self.front is None:
            self.front= new_node
            self.rear=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node
#Add a customer to the queue (Enqueue).
    def dequeue(self):
        if self.front is None:
            print("stack is empty")
        else:
            temp=self.front
            print(" delete customer id is :",temp.customerid)
            self.front=self.front.next
            if self.rear is None:
                self.rear =None
#Display the first customer waiting (Peek).
    def peek(self):
        if  self.front is None:
            print("id is empty")
        else:
            print(" first customer is :",self.front.customerid)

#6. Search for a particular customer ID.
    def seqarch(self,customerid):
        temp=self.front
        while temp:
            if temp.customerid==customerid:
                print("id found",customerid)
                return
            temp=temp.next
        print("ticket not found")
    







    def display(self):
        if self.front is None:
            print("stack is empty")
        else:
            temp=self.front
            print("customer_id:")
            while temp:
                print(temp.customerid)
                temp=temp.next
            


c=customer()
c.enqueue(node(10))
c.enqueue(node(20))
c.enqueue(node(30))
c.enqueue(node(40))
c.enqueue(node(50))
c.display()
c.dequeue()
c.peek()
c.seqarch(50)