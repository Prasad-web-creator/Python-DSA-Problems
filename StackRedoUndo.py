

class StackUndoRedo:
    def __init__(self):
        self.undo = []
        self.redo = []
        
    def push(self,data):
        self.undo.append(data)
    
    def pop(self):
        self.redo.append(self.undo[-1])
        return self.undo.pop()
    
    def Undo(self):
        
        if self.undo != [] : print(self.undo[-1])
        self.undo.pop()
    
    def Redo(self):
        
        if self.redo != [] : print(self.redo[-1])
        self.redo.pop()
    
    def stackList(self):
        print(self.undo)
    
    

stack = StackUndoRedo()

stack.push("Google")
stack.push("Youtube")
stack.push("Instagram")
stack.push("Twitter")

stack.stackList()
stack.pop()
stack.stackList()
stack.Redo()
stack.Undo()




        