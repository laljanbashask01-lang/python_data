nums=list(map(int,input().split()))
if len(nums)==1:
        print('0')
else:
    i=0
    j=len(nums)
    l=[0]
    l1=[0]
    l2=[]
    k=0
    k1=0
    while(i<len(nums)):
        if i<=len(nums)-2:
            k=k+nums[i]
            l.append(k)
            
            i+=1
        if j>1:
            k1=k1+nums[j-1]
            l1.append(k1)
           
            j=j-1
        if j==1:
             break
    l11=l1[::-1]
    for i in range(len(l)):
         l2.append(abs(l[i]-l11[i]))
    print(l2)
    