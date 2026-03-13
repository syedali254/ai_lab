import numpy as np 

data=np.random.rand(5,3)

#print(data)

mean=np.mean(data,axis=0)

std=np.std(data,axis=0)

result=(data-mean)/std
print(result)
print("--------------------------------")
result[result <0]=0

print(result)