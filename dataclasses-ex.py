from dataclasses import dataclass
@dataclass
class person:
    name:str
    age:int
    color:str
    def check(self):
        print("the name is {} and age {} and color is {}".format(self.name,self.age,self.color))

p=person('basha',24,'blue')
p.check()