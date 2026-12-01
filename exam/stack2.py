#Create a class named BrowserHistory.
class browserhistory:
    def __init__(self):
        self.history=[]

    def push(self,search_history):
        self.history.append(search_history)
        print("insert history",search_history)  

    def pop(self):
        if len(self.history) == 0:
            print("history is emplty")
        else:
            delete_history=self.history.pop()
            print("\n delete_history",delete_history)         
    def display(self):
        print("\n browser history",self.history)

    def count(self):
        print("\n total history",len(self.history))  

    def peek(self):
        print("\n top history",self.history[-1])  

    def search(self,search_history):
        if search_history in self.history:
            print(" \n history existed")
        else:
            print("history not found")    

s1=browserhistory()
s1.push("googlecom")
s1.push("youtubecom")
s1.push("facebookcom")
s1.push("instagramcom")

s1.display()

s1.peek()

s1.search("googlecom")

s1.count()
s1.pop()