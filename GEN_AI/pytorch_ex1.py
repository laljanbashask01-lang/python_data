import torch
import numpy as np

print("=" * 80)
print("PYTORCH FUNDAMENTALS")
print("=" * 80)

############################################################
# 1. Python List
############################################################

python_list = [10, 20, 30, 40]

print("\nPython List")
print(python_list)
print(type(python_list))

############################################################
# 2. NumPy Array
############################################################

numpy_array = np.array([10,20,30,40])

print("\nNumPy Array")
print(numpy_array)
print(type(numpy_array))

############################################################
# 3. PyTorch Tensor
############################################################

tensor = torch.tensor([10,20,30,40])

print("\nPyTorch Tensor")
print(tensor)
print(type(tensor))

############################################################
# 4. Tensor Dimensions
############################################################

scalar = torch.tensor(5)

vector = torch.tensor([1,2,3])

matrix = torch.tensor([
    [1,2,3],
    [4,5,6]
])

tensor3d = torch.randn(2,3,4)

tensor4d = torch.randn(8,3,224,224)

tensor5d = torch.randn(4,16,3,224,224)

print("\nTensor Dimensions")
print("0D:", scalar.shape)
print("1D:", vector.shape)
print("2D:", matrix.shape)
print("3D:", tensor3d.shape)
print("4D:", tensor4d.shape)
print("5D:", tensor5d.shape)

############################################################
# 5. Shape
############################################################

print("\nShape")
print(matrix.shape)

############################################################
# 6. Size
############################################################

print("\nSize")
print(matrix.size())

############################################################
# 7. Dimension
############################################################

print("\nDimensions")
print(matrix.dim())

############################################################
# 8. Number of Elements
############################################################

print("\nNumber of Elements")
print(matrix.numel())

############################################################
# 9. Data Type
############################################################

print("\nData Type")
print(matrix.dtype)

############################################################
# 10. Device
############################################################

print("\nDevice")
print(matrix.device)

############################################################
# 11. Create Different Tensors
############################################################

print("\nZeros")
print(torch.zeros(2,3))

print("\nOnes")
print(torch.ones(2,3))

print("\nRandom")
print(torch.randn(2,3))

print("\nIdentity Matrix")
print(torch.eye(3))

print("\nRange")
print(torch.arange(1,11))

############################################################
# 12. Tensor Mathematics
############################################################

a = torch.tensor([[1,2],[3,4]])

b = torch.tensor([[5,6],[7,8]])

print("\nAddition")
print(a+b)

print("\nSubtraction")
print(a-b)

print("\nMultiplication")
print(a*b)

print("\nDivision")
print(a/b)

############################################################
# 13. Matrix Multiplication
############################################################

print("\nMatrix Multiplication")
print(torch.matmul(a,b))

############################################################
# 14. Mean
############################################################

print("\nMean")
print(a.float().mean())

############################################################
# 15. Sum
############################################################

print("\nSum")
print(a.sum())

############################################################
# 16. Max
############################################################

print("\nMaximum")
print(a.max())

############################################################
# 17. Argmax
############################################################

print("\nArgmax")
print(a.argmax())

############################################################
# 18. Reshape
############################################################

x = torch.arange(12)

print("\nOriginal")
print(x)

print("\nReshape")
print(x.reshape(3,4))

############################################################
# 19. View
############################################################

print("\nView")
print(x.view(2,6))

############################################################
# 20. Unsqueeze
############################################################

v = torch.tensor([1,2,3])

print("\nOriginal Shape")
print(v.shape)

v = v.unsqueeze(0)

print("After Unsqueeze")
print(v.shape)

############################################################
# 21. Squeeze
############################################################

v = v.squeeze()

print("After Squeeze")
print(v.shape)

############################################################
# 22. Transpose
############################################################

m = torch.tensor([
    [1,2,3],
    [4,5,6]
])

print("\nTranspose")
print(m.T)

############################################################
# 23. Stack
############################################################

a = torch.tensor([1,2,3])

b = torch.tensor([4,5,6])

print("\nStack")
print(torch.stack((a,b)))

############################################################
# 24. Concatenate
############################################################

print("\nConcatenate")
print(torch.cat((a,b)))

############################################################
# 25. GPU
############################################################

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print("\nCurrent Device")
print(device)

gpu_tensor = torch.tensor([1,2,3]).to(device)

print(gpu_tensor)

############################################################
# 26. Real NLP Tensor
############################################################

batch = 32
sequence_length = 100
embedding_size = 768

nlp_tensor = torch.randn(batch,
                         sequence_length,
                         embedding_size)

print("\nNLP Tensor Shape")
print(nlp_tensor.shape)

############################################################
# 27. Real Image Tensor
############################################################

images = torch.randn(16,3,224,224)

print("\nImage Tensor Shape")
print(images.shape)

############################################################
# 28. Real Video Tensor
############################################################

videos = torch.randn(8,30,3,224,224)

print("\nVideo Tensor Shape")
print(videos.shape)

print("\nProgram Completed Successfully")