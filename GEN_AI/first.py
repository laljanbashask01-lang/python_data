'''s=input()
k=s
c=0
str=''
for i in range(len(s)):
    for j in range(len(s)):
        if s[i]==s[j]:
            c=c+1
    print(s[i],c)
    if c==1:
        str=str+s[i]
        c=0
    c-0
print(str)'''
'''s=input()
s1=''
k=[]
for i in range(len(s)):
    s1=s[i]
    for j in range(i+1,len(s)):
        if s[j] not in s1:
            s1=s1+s[j]
        else:
            break
    k.append(s1)
print(k)'''
l=list(map(int,input().split()))
k=sorted(l)
print(k)
k2=[]
for i in range(len(k)):
   k1=[]
   k1.append(k[i])
   for j in range(i+1,len(k)):
      if k[i]==k[j]-1:
         k1.append(k[j])
         i=j
         print(k1)
    
print(k1)
    
    
   
   

         
         
         

      





        
        



