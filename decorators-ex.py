#copy fun
def new():
    return "welcome to the world"
v=new()
del new
print(v)
v1=v
print(v1)
#print(new())
#clousure
def fun1():
    msg="good morning"
    def fun2():
        print("hi basha")
        print(msg)
        print("how are you")
    return fun2()
f=fun1()
