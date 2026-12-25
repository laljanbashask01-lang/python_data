'''l=[1,2,3,4,5,6]
print(l)
l.append(20)
print(l)

l.pop()
print(l)
l.insert(3,4000)
print(l)
l[2:]
print(l)
print(l[-1:])
print(min(l))
print(max(l))
l2=[222,333]
l.extend(l2)
print(l)'''

'''set @ dictionary'''
'''k=[1,2,2,2,2,2]
print(set(k))
dict={'a':1,'b':2,'c':3,'d':4}
for i in dict:
    print(i)
for i in dict.values():
    print(i)
for i in dict.items():
    print(i)
print(dict['a'])
dict['c']=20
print(dict)'''
'''numpy'''
import numpy as np
a=np.arange(0,20).reshape(4,5)
print(a)
print(a[2:,:3])
a1=np.arange(0,8).reshape(2,4)
a2=a1.copy()
a1[1][2]=300
print(a1)
print(a2)
print(np.random.randint(0,100,8).reshape(4,2))
