import matplotlib.pyplot as plt
import numpy as np
a=np.arange(1,10)
b=np.arange(11,20)
b=a*a
print(b)
#plt.scatter(a,b,c='r') scatter means getting dots in graph
plt.plot(a,b,'b-') #plot getting straight line
plt.plot(a, b, color='green', linestyle='--', marker='o')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.title('2d graph')
plt.savefig('mat.jpg')
plt.show()