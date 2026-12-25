
'''print(eval("10+20"))

print(("x*y+z",{"x":20,"y":30,"z":12}))'''
nums=list(map(int,input().split()))
k=int(input())
l = []

for i in range(len(nums)):
    for j in range(i + 1, len(nums) + 1):
        list=nums[i:j]
        l.append(max(list)-min(list))
l1=sorted(l)
res=0
res1=len(l1)
while(k>0):
    res=res+l1[res1-1]
    k=k-1
print(res)





    
         
                
                
        


         

    









