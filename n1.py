import numpy as np

a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[9,8,7],[6,5,4],[3,2,1]])

print(a @ b)              # matrix multiplication
print("------------")

print(a + b)              # element-wise addition
print("------------")

#print(np.linalg.inv(b))   # inverse of matrix
print("------------")

print(np.linalg.det(b))   # determinant


data=np.array([10,32,42,12,56])
y = np.array([15,25,35,45,55])

print(np.percentile(y,25))
mean=np.mean(data)
std=np.std(data)
corr=np.corrcoef(data,y)   #hours studied , marks  height vs weight
print(corr)

cov=np.cov(data,y)
print(f"covariance is: {cov}")


import numpy as np

rand=np.random.rand(3,2)
print(rand)


zeros=np.zeros((2,3))
print(zeros)

eye=np.eye(3)
print(eye)

arr=np.array([31,30,4,56])
print(np.sort(arr)[::-1])

spec=arr[arr>30]
print(spec)