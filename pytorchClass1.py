zimport torch
torch.__version__

# Scalar
scalar = torch.tensor(7)
scalar

# Vector
vector = torch.tensor([7, 7])
vector.shape

# Tensor
TENSOR = torch.tensor([[[1, 2, 3],
                        [3, 6, 9],
                        [2, 4, 5]]])
TENSOR.shape

# Create a random tensor of size (3, 4)
random_tensor = torch.rand(size=(3, 4))
random_tensor, random_tensor.dtype
