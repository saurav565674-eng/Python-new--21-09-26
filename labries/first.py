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


print(mark[:,1])        #mark of second subject (column)
print(mark[0])          #mark of first student
print(mark[1,2])        #mark of second student value at 2nd row , 3rd column
print(mark[0:2,:])      #mark of first 2 student

#artimatic operation
print(mark+5)           # add 5 to every element of every
print(mark*2)
print(mark-2)
print(mark/2)

#aggeration function
print(mark.sum())
print(mark.mean())
print(mark.min())
print(mark.max())

#axis operation
print(marks.mean(axis=0))           #subject wise average
print(marks.mean(axis=1))           #student wise average

