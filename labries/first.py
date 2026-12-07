import numpy as np
marks = np.array([10,20,30,40,50])
print(marks)

mark=np.array([
    [15 ,23,45,66,32],
    [73 ,52,34,82,45],
    [13 ,24,48,62,38],
    [85 ,53,25,63,34]
])
print(mark)
print(mark.ndim)        #print dimession of array
print(mark.shape)       #print no of rows and column
print(mark.size)        #count of total element
print(mark.dtype)       #data type of array

print(np.zeros((3,3)))
print(np.ones((2,3)))
print(np.arange(1,11))
print(np.linspace(0,100,5))     #5 stand for 5 parts or 5 chunks
