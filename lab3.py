import numpy as np 

a=np.array([[-1,2,-3],
            [4,-5,6],
            [7,8,-9]])

print(a)
pos=a[a>0]
print(pos)

indices=[4,5,8]
data=a[indices]

print(data)