import datetime
now=datetime.datetime.now()
class parentclass:
    base_price=2000
    def __init__(self,name,age):
        self._name=name
        self._age=age
    def confirm(self):
        print("the name is {} and age is {}".format(self._name,self._age))
    @classmethod
    def inflat(cls):#access the parentclass
        cls.base_price=cls.base_price+cls.base_price*0.10
        print(cls.base_price)
    @staticmethod
    def check_year():
        print(now)
        if(now.year==2025):
            print('true')
        else:
            print('false')
        

parentclass.inflat()
parentclass.check_year()
'''child=parentclass('basha',24)
child.confirm()'''
