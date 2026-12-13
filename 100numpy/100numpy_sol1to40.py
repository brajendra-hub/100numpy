# --- Problem 1 ---
import numpy as np


# --- Problem 2 ---
import numpy as np

print(np.__version__)

# --- Problem 3 ---
import numpy as np

nullvect = np.zeros(10)

print(nullvect)

# --- Problem 4 ---
import numpy as np

n = int(input())
arr = np.zeros((n , n)) # create a 2D array of zeros with shape (n, n) (for test case)
memory = arr.size * arr.itemsize # memory size = no. of elements * size of each element in bytes

print(memory)

# --- Problem 5 ---


# --- Problem 6 ---
import numpy as np

nullvect = np.zeros(10)
nullvect[4] = 1 # 5th element with index 4 is set to 1
print(nullvect)

# --- Problem 7 ---
import numpy as np

vect = np.arange(10,50)

print(vect)

# --- Problem 8 ---
import numpy as np

vect = np.arange(1,10) # vect 1,2,3,4,5,6,7,8,9
rev_vect = vect[::-1] # start from the end and move backwards with subtracting "-1" from last index
print(vect)
print(rev_vect)

# --- Problem 9 ---
import numpy as np

vect = np.array(np.arange(1,10).reshape(3,3))

print(vect)

# --- Problem 10 ---
import numpy as np

vect = np.array([1,2,0,0,4,0])
nzero_indice = np.nonzero(vect)[0]
print(nzero_indice)

# --- Problem 11 ---
import numpy as np

identity = np.eye(3,3, dtype=int) # change data type to int

print(identity)

# --- Problem 12 ---
import numpy as np

arr = np.array(np.random.rand(3,3,3))

print(arr)

# --- Problem 13 ---
import numpy as np

arr = np.array(np.random.rand(10,10))

max = arr.max()
min = arr.min()

print(arr , "\nmax:" , max, "\nmin:" , min)


# --- Problem 14 ---
import numpy as np

vect = np.array(np.random.rand(30))
mean = np.mean(vect)
print(vect, "\nmean:", mean)

# --- Problem 15 ---
import numpy as np

n = int(input())
arr = np.zeros((n, n))
arr[0,:] =1 #set first row (all elements ":") to 1
arr[-1,:] =1 #set last row (all elements ":") to 1
arr[:,0] =1 #set first column (all elements ":") to 1
arr[:,-1] =1 #set last column (all elements ":") to 1
print(arr)

# --- Problem 16 ---
import numpy as np

arr = np.ones((5, 5))

padded_arr = np.pad(arr, pad_width=1, mode='constant', constant_values=0)

print(arr)

print(padded_arr)


# --- Problem 17 ---
import numpy as np

print(0 * np.nan) # nan is not equal to any number, hence @ * nan is nan itself
print(np.nan == np.nan) # False, because nan is not equal to itself
print(np.inf > np.nan) # False, because inf is not greater than nan (can't compare)
print(np.nan - np.nan) # nan, because nan minus nan is undefined
print(np.nan in set([np.nan])) # True, because nan is in the set (it is tracable in a set)
print(0.3 == 3 * 0.1) # False, due to floating-point precision issues (ans is 0.30...4)

# --- Problem 18 ---
import numpy as np

matrix = np.diag([1, 2, 3, 4], k=-1)

print(matrix)

# --- Problem 19 ---
import numpy as np

matrix = np.zeros((8,8)) # 8X8 matrix with all zeros

matrix[1::2, ::2] =1 # Set every other element in odd rows (starting from index 1 and skipping 2 using "1::2"), even columns to 1
matrix[::2, 1::2] = 1 # Set every other element in even rows, odd columns to 1

print(matrix)

# --- Problem 20 ---
import numpy as np

index = np.unravel_index(99, (6, 7, 8)) #100th element have index 99 in (6,7,8)

# now out of 99, 56(=7*8) goes to first row (@) then remaining 43 (row 1) then which gets to 5th column (as 8*5=4@) and remaining 3 goes to 3rd depth (as 8*5+3=43)

print(index)

# --- Problem 21 ---
import numpy as np

identity2 = [[1,0],
[0,1]]

matrix = np.tile(identity2, (4, 4)) #using identiy2 as tile to create its 4x4 copies into 8x8
matrix

print(matrix)

# --- Problem 22 ---
import numpy as np

matrix = np.array(np.random.rand(5, 5)) #5x5 random matrix
normal_matrix = (matrix - matrix.min()) / (matrix.max() - matrix.min()) #normalize the matrix

print(normal_matrix)

# --- Problem 23 ---
import numpy as np

colour = np.dtype([('R', np.uint8), ('G', np.uint8), ('B', np.uint8), ('A', np.uint8)])

print(colour)

# --- Problem 24 ---
import numpy as np

matA = np.array([[1,2,3], [4,5,6], [7,8,9], [10,11,12], [13,14,15]])
matB = np.array([[1,2], [3,4], [5,6]]) #3x2 matrix
matprod = matA @ matB  #product matrix (5x2 matrix|)
print(matprod)

# --- Problem 25 ---
import numpy as np

arr = np.arange(1,11) #array with values from 1 to 10
arr[(arr > 3) & (arr < 8)] *= -1 #multiply values between 3 and 8 by -1 using *= operator
print(arr)

# --- Problem 26 ---
import numpy as np

print(sum(range(5),-1)) #here sum denotes the python fnc sum which sums 4,3,2,1,0 and -1(syntax)
from numpy import *
print(sum(range(5),-1)) #here numpy sum takes over and sums 4,3,2,1,0 (-1 is the iteration)

# --- Problem 27 ---
import numpy as np

Z = np.array([1,2])
(7%Z) # zAz VALID
(2 << Z> 2) # read from left to right , 2 moves left Z away and the result right 2 away VALID
(7<-Z) # true for negative Z and false for positive Z element VALID
(1j*Z) # 1j is iota in python VALID
(Z/1/1) # jhst divides as (Z/1)/1 convert integer array to float64 VALID
#(Z<Z>Z) # a comparison as (Z<Z) and (Z>Z) which cannot be reduced to single bool array INVALID


# --- Problem 28 ---
import numpy as np

print(np.array(arr) / np.array(0))
print(np.array(arr) // np.array(0))
print(np.array([np.nan]).astype(int).astype(float))

# --- Problem 29 ---
import numpy as np

arr = np.random.uniform(-5,5,10) #1D float array with 1@values between -5 & 5

#rounding away from zero mean ceiling for positive elements and flooring for negative one
rounded_arr = np.where(arr>0, np.ceil(arr), np.floor(arr))
print(arr)
print(rounded_arr)


# --- Problem 30 ---
import numpy as np

arrA = np.arange(1,21) #array 1,2,3...20
arrB = np.arange(10,31) #array 10,11...30
arr_same = np.intersect1d(arrA, arrB)
print(arr_same)

# --- Problem 31 ---
import numpy as np

defaults = np.seterr(all="ignore") #set warnings to ignore
print(np.ones(1)/0)

_ = np.seterr(**defaults) #set to default again
print(np.ones(1)/0)

# --- Problem 32 ---
import numpy as np

#np.sqrt(-1) return nan as it expects a real numerical value but emath module store sqrt(-1) as iota (1j) specifically np.complex128(1j)
print(np.sqrt(-1) == np.emath.sqrt(-1))

# --- Problem 33 ---
import numpy as np

today = np.datetime64('today', 'D')
yesterday = np.datetime64('today', 'D') -np.timedelta64(1, 'D')
tomorrow = np.datetime64('today', 'D') +np.timedelta64(1, 'D')

print("yesterday:",yesterday)
print("today:",today)
print("tomorrow:",tomorrow)

# --- Problem 34 ---
import numpy as np

#using arange module to loop from 1/7/2026 to 1/8/2016 (excluded)
dates = np.arange('2016-07-01', '2016-08-01', dtype= 'datetime64[D]')

print(dates)

# --- Problem 35 ---
import numpy as np

#compute ((A+B)*(-A/2)) in place (without copy)
A=2
B=3 # ((A+B)*(-A/2)) = -5

B += A # B = A+B now
A*= 0.5 # A is now A/2 now
A *= -B # A is -0.5*A(A+B) which is the required expression

print(A)

# --- Problem 36 ---
import numpy as np

arr = np.random.uniform(0, 10, 10) #random array with 10 float elements between 0 & 10
int_arrl = arr // 1
int_arr2 = arr - arr%1
int_arr3 = np.floor(arr)
int_arr4 = np.trunc(arr)

print(arr)
print(int_arrl)
print(int_arr2)
print(int_arr3)
print(int_arr4)

# --- Problem 37 ---
import numpy as np

matrix = np.zeros((5,5)) #null 5x5 matrix
matrix += np.arange(5) #adding [0,1,2,3,4] with all rows of matrix
print(matrix)

# --- Problem 38 ---
import numpy as np

rand_num = np.random.randint([1000]*10) #generates 10 random integers between 1 & 1000(can take any limit)
arr = np.array(rand_num) #creates a random vect with the elements of rand_num

print(arr)

# --- Problem 39 ---
import numpy as np

vect = np.random.rand(5) #creates a random vect with elements between 0 & 1

print(vect)

# --- Problem 40 ---
import numpy as np

vect = np.random.rand(10)
sort_vect = np.sort(vect)
print(vect)
print(sort_vect)