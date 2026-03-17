# Class creation
class myclass:
# private variable
    __priveVar = 27
# private method
    def __priveMeth(self):
        print("I'm inside class myclass")
# Function to print value of private variable    
    def hello(self):
        print("Private variable value:",myclass.__priveVar)
# Object creation and method cell
foo = myclass()
foo.hello()
foo.__priveMeth 


