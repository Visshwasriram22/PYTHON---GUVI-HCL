import numpy as np
'''arr = np.array([1,2,3,4,5], dtype='int32')
print(arr)
print(type(arr))
print(arr.shape)
print(arr.size)
print(arr.itemsize)
print(arr.ndim)'''

'''arr2d = np.array([
    [1,2,3],
    [4,5,6]
])
print(arr2d)
print(type(arr2d))
print(arr2d.shape)
print(arr2d.size)
print(arr2d.itemsize)
print(arr2d.ndim)'''


import matplotlib.pyplot as plt

plt.figure(figsize=(20,6))
plt.plot([1,2,3,4],[10,12,14,15],marker="o",color="teal")
plt.title('mothly revenue trend')
plt.xlabel('date')
plt.ylabel('revenue($)')
plt.grid(True)
plt.show()


