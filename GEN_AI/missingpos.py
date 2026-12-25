l=list(map(int,input().split()))
k=sorted(l)
l1=[]
print(k)
c=1
c1=0
for i in range(len(k)):
    if k[i]==k[-1]:
        l1.append(k[i]+1)
        break

    elif(k[i]+1==k[i+1]):
        c1=1
    elif k[i+1]>k[i]+1:
        o=k[i]+1
        if (o>0):
            l1.append(k[i]+1)
            break
if 1 not in k:
    b=1
    print(b)
else:
    print(l1)


