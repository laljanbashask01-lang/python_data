'''s=input()
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)'''

'''s=input()
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
for j in d:
    if d[j]==1:
        print(j)
        break'''
l=list(map(int,input().split()))
n=int(input())
l2=[]
for i in range(len(l)-n+1):
    
    l1=l[i:n]
    print(l1)
    k=0
    for j in l1:
        k=k+j
    n=n+1
    print(k,'b')
    l2.append(k)
print(max(l2))


