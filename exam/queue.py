#Initialize an empty list named students.
class addmission:
    def __init__(self):
        self.student=[]
#Create an enqueue() method to add student names.
    def enqueue(self,student_name):
        self.student.append(student_name)
        print("student name ",student_name)

#Display the removed student.
    def display(self):
        print("\n all student :",self.student)
#Create a dequeue() method to remove the first student.
    def dequeue(self):
        if len( self.student)==0:
            print("stack is empty")
        else:
            remove_student=self.student.pop(0) 
            print("remove student is",remove_student) 

    #Write a peek() method to display the first student in the queue.
    def    peek(self):
        if len(self.student)==0:
            print("no stuent :")
        else:    
            print("first student is",self.student[0])     

     #Display the removed student.
              
a1=addmission()
a1.enqueue("devyani")
a1.enqueue("chetana")         
a1.enqueue("khushi") 
a1.enqueue("shruti") 
a1.enqueue("kasturi") 

a1.dequeue()
a1.display()
a1.peek()