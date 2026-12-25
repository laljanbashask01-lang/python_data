nums=list(map(int,input().split()))
k=set(nums)
p=sorted(k)
l=nums
for i in range(len(l)):
    l1=l[i+1:]
    l2=nums[:i+1]
    l3=l1+l2
    print(l3)
    if l3==p:
        print('true')
        break
if l3!=p:
    print('false')

            