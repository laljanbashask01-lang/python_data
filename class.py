class vehicle:
    def __init__(self,name,no):
        self.name1=name
        self.no1=no
    def print(self):
        print(f"the name of vehicle is{self.name1} and number is {self.no1}")
veh=vehicle('skoda',124)
b=vehicle('benz',000)
veh.print()
b.print()
