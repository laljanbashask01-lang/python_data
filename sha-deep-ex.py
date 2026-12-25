#shallow
import copy
l1=[1,2,3,4,5,6,7,8]
l2=l1.copy()
l1[2]=2000
print(l1,l2) # single list not impact
l3=[[1,2,3,4],[5,6,7,8]]
l4=l3.copy()
l3[0][2]=1500
print(l3,l4) #nested list it will impact
#deepcopy

s1=[1,2,3,4]
s2=copy.deepcopy(s1)
s1[2]=200
print(s1,s2)# single list not impact
s3=[[1,2,3,4],[5,6,7,8]]
s4=copy.deepcopy(s3)
s3[0][2]=999
print(s3,s4) #nested list it will not impact