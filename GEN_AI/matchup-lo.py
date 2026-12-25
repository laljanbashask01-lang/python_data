word=input()
j=0
c=0
l=[]
for i in range(len(word)):
    if word[i].islower():
        if word[i] not in l:
            while(j<len(word)):
                if word[j].isupper():
                    if word[i]==word[j].lower():
                        l.append(word[i])
                        j+=1
                        c+=1
                        break
                    else:
                        j+=1
print(c)


