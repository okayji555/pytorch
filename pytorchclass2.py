import torch 

torch.__version__

zeros = torch.zeros(size=(3,4))
zeros, zeros.dtype

ones = torch.ones(size=(3,4))
ones, ones.dtype

randTensor = torch.rand(3,4)
print(randTensor)
print(f"Shape of the tensor: {randTensor.shape}")
print(f"Datatype of the tensor: {randTensor.dtype}")
print(f"Device of the tensor: {randTensor.device}")

tensor = torch.tensor([1, 2, 3])
print(tensor + 10)
print(tensor * 10)
tensor = tensor - 10 #this reassigns the tensor variable
print(tensor)


tensor = tensor + 10
print(tensor) #add and reassign

print(torch.multiply(tensor, 10))
tensor #still remains the same
