import numpy as np
l=[1,2,3,4]
a=np.array(l)
print(a)
arr=np.arange(0,20).reshape(4,5)
print(arr)
print(arr.shape)#length
print(arr[2:,1:3])
print(arr[1:,2:4])
b=np.linspace(1,20,30)
print(b)
c=([1,2,3,4,5,6,7,8])
print(c)
c1=c
c1[3]=400
print(c1)
print(c)
c2=c1.copy()
print(c2)
print(c1)
c2[2]=700
print(c2)
print(c1)

b1 = np.array([[1, 2, 3], [4, 5, 6]])
b2 = np.array([[1, 2, 3], [4, 5, 6]])

b3 = b1 * b2 
print(b3)
rand=np.random.randn(20).reshape(4,5)
print(rand)
rand1=np.random.random_sample()
lin=np.linspace(1,20,4,endpoint=False)
print(lin)