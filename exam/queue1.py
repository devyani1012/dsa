class node:
    def __init__(self,ticket):
        self.ticket=ticket
        self.next=None
class queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,new_node):
        if self.front is None:
            self.front=new_node
            self.rear=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node       
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp=self.front
            print("deleted element is ", temp.ticket)
            self.front=self.front.next
            if self.rear is None:
                self.rear=None
    def peek(self) :
        if self.front is None:
            print("Queue is empty")
        else:
            print("peek elment are ",self.front.ticket)

    def seqarch(self,ticket_id):
        temp=self.front
        while temp:
            if temp.ticket==ticket_id:
                print("id found",ticket_id)
                return
            temp=temp.next
        print("ticket not found")

    def display(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp=self.front
            print("elments are ")
            while temp:
                print(temp.ticket)
                temp=temp.next
q = queue()
q.enqueue(node(101))
q.enqueue(node(102))
q.enqueue(node(103))
q.dequeue()
q.peek()
q.seqarch(103)
q.display()