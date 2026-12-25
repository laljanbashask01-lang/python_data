
class car:
    def __init__(self,name,price,color):
        self._nm=name
        self._p=price
        self._c=color
    def check(self):
        print('the name is {} and prise is {} and color is {}'.format(self._nm,self._p,self._c))
    
audi=car('suzuki',5000,'green')
audi.check()

class truck(car):
    def __init__(self, name, price, color, load):
        super().__init__(name, price, color)
        self.ld=load
    def check1(self):
        print('the name is {} and prise is {} and color is {} and load is {}'.format(self._nm, self._p, self._c, self.ld))
        
t1=truck('tata', 4000, 'white', 6)
t1.check1()


'''sha'''
import hashlib
str='basha'
hashval=hashlib.sha384(str.encode())
print(hashval.hexdigest())


'''zip'''
l1=['a','b','c']
l2=[1,2,3]
l3=zip(l1,l2)
for i,j in l3:
    print(i,j)

''''asynchronous'''
import time
from concurrent.futures import ThreadPoolExecutor
def task(name):
    print(f"Task {name} started")
    time.sleep(2)
    print(f"Task {name} completed")
with ThreadPoolExecutor(max_workers=10) as executor:
    for i in executor.map(task,range(100)):
        print('result{}'.format(i))





