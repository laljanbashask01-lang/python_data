l1=[1,2,3,4,5]
l2=[1,2,3,4,5]
print(l1==l2)
k1=[2,4,6,8]
k2=k1
print(k1==k2)
print(k1 is k2)
l3=[7,8,9]
l4=l3.copy()
l3[1]=100
print(l3,l4)
l5=[[1,2,3],[4,5,6]]
l6=l5.copy()
l5[1][2]=500
l6[1][1]=1000
print(l5)
print(l6)
'''print(l3==l4)
print(l3 is l4)'''
