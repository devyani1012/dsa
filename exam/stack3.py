#Create a class named TextEditor.
class texteditor:
    def __init__(self):
        self.actions=[]

    # perform_action(action) – Add a new action (Push).   
    def push(self,perform_action):
        self.actions.append(perform_action)
        print("perform_action are",perform_action)

        #undo() – Remove the most recent action (Pop).
    def pop(self):
        if len(self.actions)==0:
            print("stack is empty:")
        else:
            recent_action=self.actions.pop()
            print(" \n recent deleting action:",recent_action)
#display_actions() – Display all actions.
    def display_action(self)    :
        print("\n all action",(self.actions))    
#last_action() – Display the latest action (Peek).

    def peek(self):
        if len(self.actions)==0:
            print("stack is empty")
        else:
            print("\n last action is:",self.actions[-1]) 

#count_actions() – Display total actions.
    def count(self):
        print("\n total action:",len(self.actions)) 

   #search_action(action) – Search for a particular action.  
    def search_action(self,perform_action):
        if perform_action  in self.actions:
            print("action found")
        else:
            print("action not found")                   
s1=texteditor()
s1.push("Type Hello")
s1.push("Delete Word")
s1.push("Bold Text")
s1.push("Copy Text") 

s1.display_action()
s1.peek()
s1.count()
s1.pop()
s1.search_action("type hello")

#Initialize an empty Stack named actions.