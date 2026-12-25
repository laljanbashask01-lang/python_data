'''f=open("myfile.txt",'r')
t=f.read()
print(t)
f.close()'''
'''f=open("myfile.txt",'w')
t=f.write('hello i am writing to change the content')
f.close()'''
'''f=open("myfile.txt",'a')
t=f.write("i am adding the code")
f.close()'''
with open("myfile.txt",'a')as f:
    f.write("jungle book")
    ''' with open used for u no need to close the file it automatically do it'''