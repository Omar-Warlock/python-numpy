import numpy as np
# 1d array
a = np.array([32232,2,3], dtype="int16")
print(a)
#2d array
b = np.array([[1,2,3,4],[5,6,7,8]])
print(b)

# Get Dimension
print(a.ndim)

# get shape
print(b.shape)

# 
print(a.dtype) # int 16 as assigned above

#
print(a.size)
print(a.itemsize)
print(a.nbytes)
