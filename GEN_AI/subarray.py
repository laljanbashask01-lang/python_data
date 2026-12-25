l=list(map(int,input().split()))
k=int(input())
l2=[]
output=0
for i in range(len(l)):
    c=l[i]
    if l[i]<k:
        output+=1
    for j in range(i+1,len(l)):
        c=c*l[j]
        if c<k:
            output+=1
print(output)
    




