def add(a,b):

    return 'the sum is {}'.format(a+b)
c=add(3,4)
print(c)
def fun(*p,**k):
    return p,k
print(fun('basha','john',age=25,dob=2000))
sub=lambda a,b:a-b
print(sub(40,78))
k=lambda i:i%2==0
print(k(20))
l=[1,2,3,4,5,6,7,8,9]
print(list(filter(lambda i:i%2==0,l)))
l1=[i*i for i in l]
print(l1)
l2=[2,3,4,5,6]
l3=iter(l2)
print(next(l3))
print(next(l3))

