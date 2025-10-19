# #Numpy: It is used for numerical computing in python
# # It provides support for large multi-dimensional arrays and matrices, along with a collection of mathematical functions to operate on these arrays.
# # It is a powerful library that allows for efficient numerical computations and is widely used in data science, machine learning, and scientific computing.
# # It is often used as a foundation for other libraries such as Pandas, SciPy, and scikit-learn.
# # It is an open-source library and is available for free.

# #how to declare numpy with alias

# import numpy as np
# a = np.array([1,2,3,4,5])
# print(a,type(a))

# #without alias

# import numpy 
# a= numpy.array([1,2,3,4,5])
# print(a,type(a))

# #Indexing and slicing in  numpy

# import numpy as np
# a= np.array([1,2,3,4,5])
# print(a[0])
# print(a[1:4]) # Slicing from index 1 to 3
# print(a[:3]) # Slicing from start to index 2
# print(a[2:]) # Slicing from index 2 to end
# print(a[-1]) # Last element
# print(a[-3:-1]) # Slicing from third last to second last element
# print(a[::]) # Slicing the entire array
# print(a[::1]) # Slicing the entire array with step size 1
# print(a[::2]) # Slicing with step size 2
# print(a[1::2]) # Slicing from index 1 with step size 2

# #Creating arrays with different data types
# import numpy as np
# a = np.array([1, 2, 3], dtype='int32')
# b = np.array([1.0, 2.0, 3.0], dtype='float64')
# c = np.array(['a', 'b', 'c'], dtype='str')
# print(a, a.dtype)
# print(b, b.dtype)
# print(c, c.dtype)

# #1d array
# import numpy as np
# a = np.array([1,2,3])
# print(a.ndim)

# #2d array
# import numpy as np
# a = np.array([[1,2,3],[4,5,6]])
# print(a.ndim)

# #3d array
# import numpy as np
# a = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
# print(a.ndim)

# #Creating arrays with different shapes
# import numpy as np
# # 1D array
# a = np.array([1, 2, 3])
# print(a.shape)
# # 2D array
# b = np.array([[1, 2, 3], [4, 5, 6]])
# print(b.shape)
# # 3D array
# c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
# print(c.shape)
# # 4D array
# d = np.array([[[[1, 2], [3, 4]], [[5, 6], [7, 8]]]])
# print(d.shape)
# # 5D array
# e = np.array([[[[[1, 2], [3, 4]], [[5, 6], [7, 8]]]]])
# print(e.shape)


# import numpy as np
# ar = np.array([1,2])
# print(ar.reshape(2,1)) # Reshaping to 2 rows and 1 column
# print(ar,type(ar))
# print(ar.ndim)

# #How to convert list to numpy array
# import numpy as np
# list1 = [20,30,40]
# print(list1,type(list1))

# np1 = np.array(list1)
# print(np1,type(np1))

# #How to convert tuple to numpy array
# import numpy as np
# tuple1 = (20,30,40)
# print(tuple1,type(tuple1))
# np2 = np.array(tuple1)
# print(np2,type(np2))

# #How to convert set to numpy array
# import numpy as np
# set1 = {20,30,40}
# print(set1,type(set1))

# np3 = np.array(set1)
# print(np3,type(np3))

# #How to convert dictionary to numpy array
# import numpy as np
# dict1 = {'a': 1, 'b': 2, 'c': 3}
# print(dict1,type(dict1))

# np4 = np.array(list(dict1.items()))  # Convert dictionary items to a list of tuples
# print(np4,type(np4))

# import numpy as np
# a = np.array([[1,2,3],[5,6,7]])
# print(a,type(a),a.ndim,a.shape)
# print(a[0][0])
# print(a[0][1]) 
# print(a[1][2])
# print(a[1][1])



#Assignmwnt 05/08/2025
#1. How do you create a 1D NumPy array example it?? 
import numpy as np
a = np.array([1,2])
print(a,type(a))
print(np.ndim(a))

#How do you access elements in a 1D array give me example??
import numpy as np
a = np.array([10,20,30,40,50])
print(a[0])  # Accessing first element
print(a[1])  # Accessing second element
print(a[-1])  # Accessing last element

#shape of 1d array
import numpy as np
a = np.array([10,20])
print(np.shape(a))  # Output: (2,)  one dimension with 2 elements


#What is the difference between a list and a NumPy 1D array? Given me example?
import numpy as np
ls1 = [1,2,3]
print(ls1,type(ls1))

np1 = np.array(ls1)
print(np1,type(np1))

#or

import numpy as np
lis1 = [1,2,3]
arr = np.array([1,2,3])
print(lis1*2)
print(arr*2)

#Create a 1D array with values from 0 to 9 values in example??
import numpy as np
a= np.array([0,1,2,3,4,5,6,7,8,9])
print(a,type(a))
print(np.ndim(a))

#How do you create a 2D array?
#np.array([[1,2],[3,4]]) and ndim and reshape above example??

import numpy as np
a = np.array([[1,2],[3,4]])
print(a,type(a))
print(np.ndim(a))  # Output: 2 (indicating it's a 2D array)
print(a.shape)
print(a.reshape(1,4))

#How do you access a specific row/column or element give me example??
import numpy as np
a = np.array([[1,2,3],[4,5,6]])
print(a[0][1])  # Accessing element in first row, second column
print(a[1][2])  #    Accessing element in second row, third column
print(a[0])     # Accessing first row
print(a[:, 1])  # Accessing second column (all rows)

#8. How do you create a 3D array?
#np.array([[[1,2],[3,4]],[[5,6],[7,8]]] how to shape and ndim and reshape give me example??

import numpy as np
a = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print(a,type(a))
print(a.ndim)
print(a.shape)  # Output: (2, 2, 2) indicating 2 blocks, each with a 2x2 matrix
print(a.reshape(1, 4, 2))  # Reshaping to 1 block, 4 rows, 2 columns


#doubt
#How to reshape a 3D array to 2D?
#Give me example it??

import numpy as np
a = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print(a,type(a))
print(a.ndim)
print(a.shape)  # Output: (2, 2, 2)
print(a.reshape(4, 2))  # Reshaping to 4 rows, 2 columns


#doubt
#How do you slice a 4D array?give me example it??
import numpy as np
a = np.array([[[[1,2],[3,4]],[[5,6],[7,8]]],[[[9,10],[11,12]],[[13,14],[15,16]]]])
print(a,type(a))
print(a.ndim)
print(a.shape)  # Output: (2, 2, 2, 2) indicating 2 blocks, each with a 2x2 matrix 
print(a[0, 0, :, :])  # Slicing first block, first matrix


#What is the difference between reshape() and shape give me example it ?

import numpy as np
arr = np.array([[1,2,3],[4,5,6]])
print(arr,type(arr))
print(arr.ndim)
print(arr.shape)          # shape shows the current dimensions of the array 
print(arr.reshape(3,2))   # reshape() changes the shape of the array without changing its data


#05/08/2025

#appen:adding last element
#remove: index remove
#modify: a=[10,20] --replace--40
#insert:--position--b = [1,2,3,4]--2--3 based index poition only


#appened example:
import numpy as np
arr = np.array([1,2,3])
print("original array:", arr)
arr1 = np.append(arr,4)
print("after append:",arr1)


# #remove
# import numpy as np
# arr = np.array([1,2,3])
# print("original array:", arr)
# arr1 = np.delete(arr,1)
# print("after removal:", arr1)

# #modify
# import numpy as np
# arr2 = np.array([10,20,30])
# print("original value:", arr2)
# arr2[0] = 40
# print("after modify:",arr2)

# #insert:
# import numpy as np 
# a = np.array([20,30,40])
# print(a,type(a), a.shape,a.ndim)
# inserted = np.insert(a,2,999)
# print("after insert:", inserted)


# #add a column
# import numpy as np
# arr = np.array([[1,2,3],
#                 [4,5,6]])
# print("original array: \n", arr,arr.ndim)

# new_col = np.array([[10],[20]])
# arr1 = np.hstack([arr,new_col])
# print("after adding:", arr1)


# #add a row
# import numpy as np
# arr = np.array([[10,20],
#                 [20,30]])
# print("original array:", arr)

# new_row = np.array([[100,200]])
# arr1 = np.vstack([arr,new_row])
# print("after:", arr1)

# #2d append:
# import numpy as np
# arr = np.array([[1,2,3],[4,5,6]])
# print("original array:",arr)

# new_row = np.array([7,8,9])
# arr1 = np.append(arr, [new_row], axis=0)  # Append as a new row
# print("after append:", arr1) 

#2d remove:
import numpy as np
arr = np.array([[1,2,3],[4,5,6]])
print("original array:", arr)
arr1 = np.delete(arr,1, axis=0)  # Remove the second row #axis = 0 is for rows, axis = 1 is for columns
print("after removal:", arr1)

#2d modify:
import numpy as np
arr = np.array([[10,20,30],[40,50,60]])
print("original array:", arr)
arr[0,1] = 99  # Modify the element at first row, second column
print("after modify:", arr)

#2d insert:
import numpy as np
arr = np.array([[1,2,3],[4,5,6]])
print("original array:", arr)
new_col = np.array([[7],[8]])  # New column to be inserted
arr1 = np.insert(arr, 2, new_col, axis=1)
print("after insert:", arr1)  # Insert as a new column at index 2 (third column) 


#data types in numpy
# 1. Integer (int)
# 2. Float (float)
# 3. Complex (complex)
# 4. String (str)
# 5. Boolean (bool)

import numpy as np
# 1. Integer (int)
a = np.array([1, 2, 3], dtype='int')
print(a, a.dtype)
# 2. Float (float)
b = np.array([1.0, 2.0, 3.0], dtype='float')
print(b, b.dtype)
# 3. Complex (complex)
c = np.array([1+2j, 3+4j], dtype='complex')
print(c, c.dtype)
# 4. String (str)
d = np.array(['a', 'b', 'c'], dtype='str')
print(d, d.dtype)

arr = np.array([10,20,30,40])
mask = arr > 25
filtered = arr[mask]
print("Filtered array:", filtered)  # Output: [30 40]

#special numpy arrays:
# 1. Zeros Array
import numpy as np
zeros_array = np.zeros((2, 2)) # Create a 2x2 array filled with zeros
print("Zeros Array:\n", zeros_array)

#for 1d zeros array
zeros_array_1d = np.zeros(5) # Create a 1D array with 5 zeros
print("1D Zeros Array:", zeros_array_1d)

# 2. Ones Array
ones_array = np.ones((3, 3)) #Create a 3x3 array filled with ones
print("Ones Array:\n", ones_array)


# 3. Identity Matrix
identity_matrix = np.eye(3)
# Create a 3x3 identity matrix
print("Identity Matrix:\n", identity_matrix)


# 4. Arrange Array
arrange_array = np.arange(0, 10, 2) # Create an array with values from 0 to 10 with a step of 2
print("Arrange Array:", arrange_array)


# 5. Random Array
random_array = np.random.rand(2, 2) # Create a 2x2 array with random values
print("Random Array:\n", random_array)  


#6.linespace Array
import numpy as np
linspace_array = np.linspace(0, 5, 5) # Create an array with 5 evenly spaced values between 0 and 5 
print("Linspace Array:", linspace_array)

#7. Diagonal Array
diagonal_array = np.diag([1, 2, 3]) # Create a diagonal array with the given values
print("Diagonal Array:\n", diagonal_array)

#8. Full Array
full_array = np.full((2, 2), 7) # Create a 2x2 array filled with the value 7
print("Full Array:\n", full_array)

#endpoint
import numpy as np      
linspace_array = np.linspace(0, 10, 5, endpoint=False) # Create an array with 5 evenly spaced values between 0 and 10, excluding the endpoint
print("Linspace Array with endpoint=False:", linspace_array)


#endpoint=True
import numpy as np
linspace_array = np.linspace(0,10,2, endpoint = True)
print("Linspace Array with endpoint=True:", linspace_array) # Output: [ 0. 10.]

#hstack and vstack
import numpy as np
# Horizontal Stack
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
hstacked = np.hstack((arr1, arr2)) # Stack arrays horizontally
print("Horizontal Stack:\n", hstacked)

# Vertical Stack
vstacked = np.vstack((arr1, arr2)) # Stack arrays vertically
print("Vertical Stack:\n", vstacked)    

#stack 2 2d arrays
import numpy as np
a =np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
stacked = np.hstack((a, b))
print("Stacked Array:\n", stacked)  # Output: [[[1 2] [3 4]] [[5 6] [7 8]]]


#vstack 2 2d arrays
import numpy as np
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
vstacked = np.vstack((a, b))
print("VStacked Array:\n", vstacked)  # Output: [[1 2] [3 4] [5 6] [7 8]]
    
#assignment 05/08/2025
#How can append,delete modify,insert,for both 1D arrays, with give me example??

import numpy as np
# 1d append
arr = np.array([1,2,3])
print("befor append:", arr)
arr1 = np.append(arr,4)  # Append 4 to the end of the array
print("after append:", arr1)

# 1d remove
arr2 = np.delete(arr,1)  # Remove the element at index 1
print("after removal:", arr2)

# 1d modify
arr3 = np.array([10,20,30])
print("before modify:", arr3)
arr3[0] = 40  # Modify the first element
print("after modify:", arr3)

# 1d insert
arr4 = np.array([10,20,30])
print("befor insert:", arr4)
new_element = 999
arr5 = np.insert(arr4, 2, new_element)  # Insert 999 at index 2
print("after insert:", arr5)  # Output: [ 10  20 999  30]

#How can append,delete modify,insert,for both 2D arrays, with give me example??
import numpy as np
# 2d append
arr = np.array([[1,2,3],[4,5,6]])
print("original array:\n", arr)
new_row = np.array([[7,8,9]])  # New row to be appended
arr1 = np.append(arr, new_row, axis=0)
print("after append:\n", arr1)  # Append as a new row

# 2d remove
arr2 = np.delete(arr, 1, axis=0)  # Remove the second row
print("after removal:\n", arr2)  # Output: [[1 2 3] [4 5 6]]

# 2d modify
arr3 = np.array([[10,20,30],[40,50,60]])
print("original array:\n", arr3)
arr3[0, 1] = 99
print("after modify:\n", arr3)  # Modify the element at first row, second column

# 2d insert
arr4 = np.array([[1,2,3],[4,5,6]])
print("original array:\n", arr4)
new_col = np.array([[6],[8]])  # New column to be inserted
arr5 = np.insert(arr4, 2, new_col, axis=1)  # Insert as a new column at index 2 (third column)
print("after insert:\n", arr5)  # Output: [[1 2 7 3] [4 5 8 6]]

#How can append,delete modify,insert,for both 3D arrays, with give me example??
import numpy as np
# 3D append
arr = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print("original array:\n", arr)
new_block = np.array([[[9,10],[11,12]]])  # New block to be appended
arr1 = np.append(arr, new_block, axis=0)
print("after append:\n", arr1)  # Append as a new block
# 3D remove
arr2 = np.delete(arr, 1, axis=0)  # Remove the second block
print("after removal:\n", arr2)  # Output: [[[1 2] [3 4]] [[5 6] [7 8]]]
# 3D modify
arr3 = np.array([[[10,20],[30,40]],[[50,60],[70,80]]])
print("original array:\n", arr3)
arr3[0, 1, 0] = 99  # Modify the element at first block, second row, first column
print("after modify:\n", arr3)  # Modify the element at first block, second row, first column
# 3D insert
arr4 = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print("original array:\n", arr4)
new_slice = np.array([[[9,10],[11,12]]])    # New slice to be inserted      
arr5 = np.insert(arr4, 1, new_slice, axis=0)  # Insert as a new slice at index 1
print("after insert:\n", arr5)  # Output: [[[1 2] [3 4]] [[9 10] [11 12]] [[5 6] [7 8]]]  \

#How to declare datatypes in numpy like int,float,str,bool can give me example??  
import numpy as np
# Integer type
int_array = np.array([1, 2, 3], dtype='int32')
print("Integer Array:", int_array, int_array.dtype)
# Float type
float_array = np.array([1.0, 2.0, 3.0], dtype='float64')
print("Float Array:", float_array, float_array.dtype)
# String type
str_array = np.array(['a', 'b', 'c'], dtype='str')
print("String Array:", str_array, str_array.dtype)
# Boolean type
bool_array = np.array([True, False, True], dtype='bool')
print("Boolean Array:", bool_array, bool_array.dtype)

#How to filter data given numpy array
 #eg:arr = np.array([10, 20, 30, 40,70,15]) when condition 30 above then filter data??
import numpy as np
arr = np.array([10,20,30,40,50])
mask = arr >30  # Create a boolean mask for elements greater than 30
filtered = arr[mask]  # Apply the mask to filter the array
print("Filtered array:", filtered)  # Output: [40 50]

#How do you create an array of all zeros in NumPy? can give for 1D and and 2D array?
import numpy as np
# 1D array of zeros
#zeros_1d = np.array([1,2,3])
zeros_1d = np.zeros(5)  # Create a 1D array with 5 zeros
print("1D Zeros Array:", zeros_1d)
# 2D array of zeros
zeros_2d = np.zeros((2, 3)) # Create a 2D array with shape (2, 3) filled with zeros         
print("2D Zeros Array:\n", zeros_2d)  # Output: [[0. 0. 0.] [0. 0. 0.]]


#How do you create a 3x3 array of all ones give me example?
import numpy as np
ones_array = np.ones((3, 3))  # Create a 3x3 array filled with ones
print("3x3 Ones Array:\n", ones_array)  # Output: [[1. 1. 1.] [1. 1. 1.] [1. 1. 1.]]

#How do you create a 2x2 array of all ones can give me example?
import numpy as np
ones_array = np.ones((2,2))  # Create a 1D array with 3 ones
print("2x2 ones Array:\n", ones_array)  # Output: [1. 1. 1.]

#How do you create a 2×3 array filled with 7s can give me example?
import numpy as np
full_array = np.full((2, 3), 7)  # Create a 2x3 array filled with the value 7
print("2x3 Full Array:\n", full_array)  # Output: [[7 7 7] [7 7 7]]

#How do you create a 2D identity matrix of size 3x3 can give me example?
import numpy as np
identity_matrix = np.eye(3)  # Create a 3x3 identity matrix
print("3x3 Identity Matrix:\n", identity_matrix)  # Output: [[1. 0. 0.] [0. 1. 0.] [0. 0. 1.]]

#how to find spacial numpy array ...1)arange(), 2)linspace(),3)np.random.rand(),
#4)np.hstack() ,5)np.vstack() can give me one example it?? and 1 Dimension and 2Dimension find it..?

#1d
#arrange:
import numpy as np
a = np.array([1,2])
print("befor arage:", a)
a1 = np.arange(0,5)
print("after arrange:", a1)
#2d:
import numpy as np

a = np.array([[1,2]])
print("before arange:",a)
a1 = np.arange(0,10,2)
print("after arange:", a1)

#1d linspace
import numpy as np
a = np.linspace(0,5,5)
print("linspaced values:",a)
#2d
import numpy as np  
a = np.linspace(0,1,2)
a1 = np.linspace(0,2,3)
a,a1 = np.meshgrid(a,a1)
print("a:\n",a)
print("y:\n",a1)

#1d random.rand()
import numpy as np
a = np.random.rand(3)
print("random values:",a,a.ndim)
#2d
import numpy as np
a = np.random.rand(2,2)
print("random values:",a,a.ndim)


#1d hstack
import numpy as np
a = np.array([1,2])
b = np.array([3,4])
a1 = np.hstack([a,b])
print("after hstack:",a1)
#2d
import numpy as np
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[8,9]])
a1 = np.hstack([a,b])
print("stacked values:",a1)

#2d vstack
import numpy as np
a = np.array([9,6,7])
b = np.array([5,7,8])
a1 = np.vstack([a,b])
print("stacked:",a1,a1.ndim)
print(a1.size) #shows the total number of elements in the array

#08/08/2025
#advanced concepts in numpy
#1d
import numpy as np
a = np.array([1,2,3])
b = np.array([4,5,6])
c = a+b
print("addition:", c)  

#using function can add
result = np.add(a,b)
print(result)  
#or
def add_arrays(arr1, arr2): #here defining a function to add two arrays
    return arr1 + arr2 #and returning the result of addition
result = add_arrays(a, b) # calling the function with arrays a and b
print("addition using function:", result)  

#2d
import numpy as np
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
c = a + b
print("addition:", c) 
#using function can add
result = np.add(a, b)
print(result)  
# def add_2d_arrays(arr1, arr2):
#     return arr1 + arr2
# result = add_2d_arrays(a, b)
# print("addition using function:", result) 

#scaler
import numpy as np
a = np.array([1,2,3])
result = np.add(a, 5)  # Adding a scalar value to each element
print("addition with scalar:", result) 
#or
def add_scalar(arr, scalar):
    return arr + scalar
result = add_scalar(a, 5)  # Calling the function with array a and scalar 5
print("addition with scalar using function:", result)  # Output: [6 7 8]

#subraction
#1d
import numpy as np
a = np.array([10,20,30])
b = np.array([5,15,25])
c = a - b
print("subtraction:", c) 
#using function can subtract
result = np.subtract(a, b)
print(result)  

#multiply
import numpy as np
a = np.array([1,2,3])
b = np.array([4,5,6])
c = a * b
print("multiplication:", c)
# Output: [ 4 10 18]
#using function can multiply
result = np.multiply(a, b)
print(result) 

#dividing
import numpy as np
a = np.array([10,20,30])
b = np.array([2,5,10])
c = a / b
print("division:", c)

#logical operators:
import numpy as np
a = np.array([1,2,3])
b = np.array([2,3,4])
print("equal:", a==b) 
print("not equal:", a!=b)  
print("greater than:", a > b)
print("less than:", a < b) 
print("greater than or equal to:", a >= b)
print("less than or equal to:", a <= b) 

#AND operator:
import numpy as np 
a = np.array([1,2,3])
b = np.array([4,5,6])
result = (a>1) & (b<6)
print(result)

#OR operation:
import numpy as np
a = np.array([1,2,3])
b = np.array([4,5,6])
result = (a>1) | (b<6)
print(result)

#NOT operation:
import numpy as np
a = np.array([1,2,3])
result = ~(a > 1)

#conditional statements:

import numpy as np
a = np.array([10,20,30])
mask = a>25
print(mask) # # Output: [False False  True]  # Boolean mask indicating where the condition is metprint(a[mask]) #we use mask to filter the array based on the condition it gives boolean array where True indicates the condition is met

#basic filtering
import numpy as np
a = np.array([10, 20, 30, 40, 50])
filtered = a[a>25] 
print(filtered) 
#set values based on condition
import numpy as np
a = np.array([10, 20, 30, 40, 50])
a[a > 25] = 100  # Set values greater than 25 to 100
print(a)  # Output: [ 10  20 100 100 100]

#combine conditions and operators
import numpy as np
a = np.array([10, 20, 30, 40, 50])
mask = (a > 20) & (a < 50)  # Combine conditions using AND operator
filtered = a[mask]  # Filter the array based on the combined condition or filtered = a[(a > 20) & (a < 50)] instead of using mask
print(filtered)  # Output: [30 40]

#1d array filter even numbers
import numpy as np
a = np.array([1, 2, 3, 4, 5, 6])
even_mask = a % 2 == 0
filtered_even = a[even_mask]
print("Even numbers:", filtered_even)  # Output: [2 4 6]

#or
import numpy as np
a = np.array([1, 2, 3, 4, 5, 6])
even_number = a[a % 2 == 0]
print("Even numbers:", even_number)  # Output: [2 4 6]

#2d array filter even numbers
import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6]])
even_mask = a % 2 ==  0 # here we are creating a mask for even number
filtered_even = a[even_mask] #here we are filtering the 2d array using the mask
print("Even numbers in 2D array:", filtered_even)  # Output: [2 4 6]
#or
import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6]])
even_numbers = a[a % 2 == 0]# here directly filtering the 2d array using the condition 
print("Even numbers in 2D array:", even_numbers)  # Output: [2 4 6]

#filter odd numbers
import numpy as np
a = np.array([1, 2, 3, 4, 5, 6])
odd_mask = a % 2 != 0
filtered_odd = a[odd_mask]  # Filter the array for odd numbers
print("Odd numbers:", filtered_odd)  # Output: [1 3 5]
#or
import numpy as np
a = np.array([1, 2, 3, 4, 5, 6])
odd_numbers = a[a % 2 != 0]  # Directly filter the array for odd numbers
print("Odd numbers:", odd_numbers)  # Output: [1 3 5]

#identify positive and negative values:
import numpy as np
a = np.array([-10, 20, -30, 40, -50])
positive_mask = a > 0  # Create a mask for positive values
negative_mask = a < 0
filtered_positive = a[positive_mask]  # Filter the array for positive values
filtered_negative = a[negative_mask]
print("Positive values:", filtered_positive)  # Output: [20 40]
print("Negative values:", filtered_negative)  # Output: [-10 -30 -50]
#or
import numpy as np
a = np.array([-10, 20, -30, 40, -50])
positive_values = a[a > 0]
negative_values = a[a < 0]
print("Positive values:", positive_values)  # Output: [20 40]
print("Negative values:", negative_values)  # Output: [-10 -30 -50]

#1 dimensional min,max,average,sum,std,var

import numpy as np
a = np.array([10,20,30,40,50])
print("Min:" , np.min(a))
print("Max:", np.max(a))
print("average:", np.average(a))
print("Mean:" , np.mean(a))
print("median:", np.median(a))
print("standard Deviation:", np.std(a))
print("variance:", np.var(a))

#2d
import numpy as np
a = np.array([[10,20,30],[40,50,60]])
print("Min:", np.min(a))
print("Max:", np.max(a))
print("average:", np.average(a))
print("Mean:", np.mean(a))
print("median:", np.median(a))
print("standard Deviation:", np.std(a))
print("variance:", np.var(a))

#find the dot product of two matrices
import numpy as np
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
dot = np.dot(a,b)
print(dot)

#find common value between 2 arrays
import numpy as np
a = np.array([1,2,3])
b = np.array([5,6,7])
common = np.intersect1d(a,b)
print(common)

#remove all duplicates from an array
import numpy as np
arr = np.array([1,2,3,4,5])
arr1 = np.unique(arr)
print(arr1)

#get the indices of non-zero elements
import numpy as np
arr = np.array([1,5,6,7,8,0,9,0])
indices = np.nonzero(arr)
print(indices)

#sort a numpy as array
import numpy as np
arr = np.array([3,2,1])
arr1 =  np.sort(arr)
print(arr1)


#doubt
#sort a numpy array rowwise and column wise
# import numpy as np
# arr = np.array([[3,1,2],
#                [5,6,7]])
# # sorted_row = np.sort(arr,axis=1)
# # print("row-wise:\n:", sorted_row)

# sorted_row = np.sort(arr,axis=0)
# print("row-wise:\n:", sorted_row)


#ro-wise and col-wise sum,max,min

import numpy as np
a = np.array([[1,5,9],
              [4,5,7]])

print("row-wise max:" , np.max(a, axis=1))
print("column-wise max:" , np.min(a, axis=0))

print("row-wise min:" , np.min(a, axis=1))
print("column-wise min:" , np.min(a, axis=0))

print("row-wise sum:" , np.sum(a, axis=1))
print("column-wise sum:" , np.sum(a, axis=0))

# #4d reshape

# import numpy as np
# d = a.reshape(2,2,2,3)  # Reshape to 2 blocks, each with a 2x2 matrix and 3 elements (2sets,1 set as 1 block, 2 rows,3 columns)
# print("4D array:\n", d)

# #5d reshape
# import numpy as np
# e = a.reshape(1,2,1,2,3)  # Reshape to 1 block, 2 rows, 1 column, 2 sets of 3 elements(1 group, 2 sets each set has 1 block,2 rows, 3 columns0)
# print("5D array:\n", e)  # Output: [[[[[1 5 9] [4 5 7]]]]]

import numpy as np
a = np.array([10, 20, 30, 40, 50])
filtered = a[a>25] 
print(filtered)
