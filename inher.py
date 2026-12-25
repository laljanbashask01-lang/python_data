class parent:
    def __init__(self,name,age):
        self._name=name 
        self._age=age
    def show_details(self):
        print(f"the name is {self._name} and age is {self._age}")
class child(parent):
    def show(self):
        print("your my father")


s=parent('basha',20)
s.show_details()
s1=child('jan',30)
s1.show_details()
s1.show()

    