s=input()
k=0
l=[]
for i in range(1,len(s)-1):
    if k==0:
        if s[0]!=s[1]:
            print(s[0])
            l.append('1')
            break
    if s[i]!=s[i+1]:
        if s[i]!=s[i-1]:
            print(s[i])
            l.append('2')
            break
if len(l)==0:
    if s[-1]!=s[-2]:
        print(s[-1])



    