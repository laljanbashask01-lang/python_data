arr=list(map(int,input().split()))
if len(arr)==1:
    print(0)
elif arr[0]==arr[-1]:
    print(1)
else:
    c=0
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[j]==arr[-1]:
                c+=2
                k1=1
                break
            if arr[i]==arr[j]:
                i=j
                c+=1
                print(i,c,'h')
                break
            if arr[j-1]==arr[-1]:
                c+=2
                k1=1
                break
        if k1==1:
            break
    print(c)