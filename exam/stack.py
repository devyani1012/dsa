class stack:
    def __init__(self):
        self.ticket=[]

    def push(self,ticket_id):
        self.ticket.append(ticket_id) 
        print("ticket id:",ticket_id)   

    def pop(self):
        if len(self.ticket)==0:
            print("stack is emplty")
        else:
            cancelled=self.ticket.pop()
    

            print("cancelled id",cancelled)

    def peek(self):
            if len(self.ticket) == 0:
                print("Stack is empty")
            else:
                print("Top ticket:", self.ticket[-1])

     # Count
    def count(self):
        print("Total tickets:", len(self.ticket))            
            
    def display(self):
        print("Booked tickets:", self.ticket)

    def search(self, ticket_id):
        if ticket_id in self.ticket:
            print("Ticket found")
        else:
            print("Ticket not found")
    

s1=stack()
s1.push(10)
s1.push(20)
s1.push(30)

s1.count()
s1.search(20)

s1.pop()

s1.peek()
s1.display()