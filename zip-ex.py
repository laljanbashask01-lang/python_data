l1=['a','b','c']
l2=[1,2,3]
z=zip(l1,l2)
print(list(z))
z=zip(l1,l2)
for i,j in z:
    print(i,j)
d1={'a':1,'b':2,'c':3}
d2={'name':'basha','age':25,'study':'B-tech'}
zdict=zip(d1.items(),d2.items())
print(list(zdict))
zdict=zip(d1.items(),d2.items())
for (i,j) ,(i2,j2) in zdict:
    print(i,j)
    print(i2,j2)
