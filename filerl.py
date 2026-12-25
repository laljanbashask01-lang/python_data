'''f=open("myfiltxt1.txt",'r')
while True:
    line=f.readline()
    print(line)
    if not line:
        break
    print(line)
print(line)'''
with open("myfiltxt1.txt",'r') as f:
    f.seek(10)
    d=f.read(5)
    print(d)


