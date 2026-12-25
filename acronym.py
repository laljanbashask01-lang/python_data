s=input().split(" ")
k=''
for i in s:
    if i =='the' or i=='and' or i=='of':
        pass
    else:
        k=k+i[0]
print(k)
