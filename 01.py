# import numpy as np
# A = np.array([1, 2, 3, 4])
# S = int(A.sum())
# print(S)

# B = A**2
# print(B)



import numpy as np

# a = np.zeros(4)

# print(a)
# print(a.shape)
# print(a.dtype)


# b = np.zeros((4,))

# print(b)
# print(b.shape)
# print(b.dtype)


# c = np.random.random_sample(4)

# print(c)
# print(c.shape)
# print(c.dtype)

# d = np.array(["kanish", "kavya", "chintan", "gunavanth", "shashank"])
# print(f" data type of d is,{d.dtype}")
# print(d)

# e = np.random.random_integers(10000)
# print(e)

# f = np.random.random_sample(3)
# print(f)

# g = np.random.randint(1, 101, 5)
# print(g)


# a = np.random.random_integers(1, 101)
# print(a)

# attempt = 0

# while ( 1 == 1):

#    n = int(input("guess a number, "))
   
#    attempt += 1
    

#    if( n < a):
#     print("guess a bit higher number")
#    elif( n == a):
#        print("congratulations you guessed the number wright")
#        print(f"you took {attempt} attempts to guess the answer wright")
#        break


#    else:
#        print("guess a bit lower number")

# a = np.arange(4)
# print(a)
# print(a.shape)
# print(a.dtype)

# b = np.arange(4.)
# print(b)
# print(b.shape)
# print(b.dtype)

# c = np.random.rand(4)
# print(c)
# print(c.shape)
# print(c.dtype)

# d = np.array([1, 2, 3, 4])
# print(d)
# print(d.shape)
# print(d.dtype)

# e = np.array([1., 2, 3, 4])
# print(e)
# print(e.shape)
# print(e.dtype)

# f = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# X = len(f)
# for i in range(X):
#     print(f"f{i} = {f[i]}")

# b = f[0]
# print(b)

# f[0] = 90
# print(f)

# c = f[0:4:2] 
# print(c)   


# print(f"f[2].shape: {f[2].shape} f[2]  = {f[2]}, Accessing an element returns a scalar")


# a = np.array([[11, 12, 13, 14, 15],
#               [16, 17, 18, 19, 20], 
#               [21, 22, 23, 24, 25],
#               [26, 27, 28, 29, 30],
#               [31, 32, 33, 34, 35]])
# # print(a)
# # print(a.shape)
# # print(a.dtype)
# # print(a[0])
# print(np.array(a[0:2, 0:2]))

# a = np.zeros((1, 5))                                       
# print(f"a shape = {a.shape}, a = {a}")                     

# a = np.zeros((2, 1))                                                                   
# print(f"a shape = {a.shape}, a = {a}") 

# a = np.random.random_sample((1, 1))  
# print(f"a shape = {a.shape}, a = {a}") 

# A = np.array([1, 2, 3, 4])
# B = (A -2)
# print(B)
# C = B/2
# print(C)
# D = (A - 2)/(2)
# print(D)

# A = np.zeros((4,3))
# print(A)

# a = np.arange(0,11,2)
# print(a)



# X = np.array([1, 2, 3, 4, 5])

# A = np.c_[X, X**2, X**3, X**4, X**5]
# print(A)
a = np.array([[1, 2, 3, 4, 5],
              [6, 7, 8, 9, 10], 
              [11, 12, 13, 14, 15]])

A = a[:, 0]
print(A)

A = a[0]
print(A)

A = a[:, 3]
print(A)

A = a[1]
print(A)

A = a[2]
print(A)

A = a[:, 4]
print(A)

A = a[0, 4]
print(A)

A = a[2, 1]
print(A)