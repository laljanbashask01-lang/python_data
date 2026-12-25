'''class house:
    def __init__(self,name,model,color):
        #public
        self.nm=name
        self.mdl=model
        self.clr=color
h=house('building','new','blue')
print(h.nm)
h.nm='flat'
print(h.nm)'''
'''class car:
    def __init__(self,name,no,enginetype):
        #protected
        self._nm=name
        self._no=no
        self._enginetype=enginetype
class newcar(car):
    def __init(self,name,no,enginetype,color):
        super().__init__(name,no,enginetype)
        self._clr=color
c=newcar('shift',4,'diesal')
print(dir(c))
print(c._nm)
c._nm='kia'
print(c._nm)'''
class car:
    def __init__(self,name,no,enginetype):
        #private
        self.__nm=name
        self.__no=no
        self.__enginetype=enginetype
c=car('benz',9999,'petrol')
c._car__nm='audi'
print(c._car__nm)

