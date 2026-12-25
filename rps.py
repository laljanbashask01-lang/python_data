import random
list=['rock','paper','scissor']
#print(c)
r=''
c1=0
m1=0
while True:
    c=random.choice(list)
    m=input("select any one in the list : ")
    
    if m=='end':
        break
    if((m=='rock' and c=='rock') or (m=='paper' and c=='paper') or(m=='scissor' and c=='scissor')):
        r='tie'
    if((m=='rock' and c=='scissor') or (m=='scissor' and c=='paper')  or (m=='paper' and c=='rock')):
        m1=m1+1
    if((c=='rock' and m=='scissor') or (c=='paper' and m=='rock') or (c=='scissor' and m=='paper')):
        c1=c1+1
    print(c)
    print('your score is ',m1)
    print('computer score is ',c1)
if(m1>c1):
    print('you win')
else:
    print('computer win')
   
    
    

      

