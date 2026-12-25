def mainclass(func):
    print("hello")
    def subclass():
        print("hi")
        func()
        #func("welcome to india")
        #print(func([1,2,3,4,56]))
    return subclass
@mainclass
def decoratorclass():
    print("decorator class")
#v= mainclass(print)
#v=mainclass(len)
decoratorclass()

