import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
x=np.arange(1,4)
y=np.arange(5,8)
print(x,y)
c=['apple','mango','banana','grapes']
d=[1,2,3,4]
size=[2,3,4,5]
label=['a','b','c','d']
plt.plot(x,y,'g')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.title('2d graph')
plt.show()


plt.bar(c,d,color='blue')
plt.show()

plt.pie(size,labels=label,autopct='%1.1f%%')
plt.show()