#!/usr/bin/env python
# coding: utf-8

# # Practical 1 - Arrays, Reshaping, Indexing 
# 
# **Exercise 1**: Start by loading the `numpy` library (with alias `np`).

# In[1]:


# import the library
import numpy as np


# ## Arrays
# 
# **Exercise 2**: Create an array `a` that corresponds to the row vector:  
# 
# $a = \left(\begin{array}{ccc}1&2&3\end{array}\right)$

# In[2]:


# create and display the array

a = np.array([1, 2, 3])
print(a)


# **Exercise 3**: Create an array `b`, corresponding to the following matrix:
# 
# $b = \left(\begin{array}{ccccc}1&2&3&4&5\\5&4&3&2&1\end{array}\right)$

# In[3]:


# create and display the array

b = np.array([[1, 5],
              [2, 4],
              [3, 3],
              [4, 2],
              [5, 1]])
print(b)


# **Exercise 4**: Using the attribute `dtype` (data type) of the array, show that Numpy inferred `b`'s data type as `int64` (64 bit integer).

# In[4]:


# display the type inferred
print(b.dtype)  # Expected: int64


# ## Reshaping
# **Exercise 5**:
# * What is the shape of the array? 
# * Can you reshape it into a 3x3 array? 
# * How about a 5x2? 
# * In what order does the reshape rearrange elements?

# In[8]:


# your code here

print(b.shape)  # Original shape: (5, 2)

# Reshape to 5x2 (same as original)

b_3x3 = b.reshape(3, 3)
print(b_3x3)




# **Exercise 6**: NumPy arrays try to infer the most general type that works with the input you've given it. What is the `dtype` of the following examples? run and check!

# In[9]:


print(
    np.array(
        [
            True,
            False,
            False,
            True,
        ]
    ).dtype
)
print(
    np.array(
        [
            1,
            2,
            5,
            1,
            2,
        ]
    ).dtype
)
print(
    np.array(
        [
            1,
            2,
            5,
            1,
            2,
            3.0,
        ]
    ).dtype
)
print(
    np.array(
        [
            1,
            2,
            "a",
            1,
            2,
        ]
    ).dtype
)

# **Exercise 7**: A vector is not the same as a matrix column or a matrix row.
# Let's see this in practice.
# 
# * create a simple vector `[1, 2, 3]`
# * create a column matrix with the same elements
# * create a row matrix with the same elements
# 
# Try to do a simple operation between these things, what do you see?
# Fix it using `reshape` or `squeeze`.

# In[10]:


# declare the vector, column and row

vector = np.array([1, 2, 3])
row = vector.reshape(1, 3)
column = vector.reshape(3, 1)

# Try an operation
print(row + column)  # Broadcasting works



# **Exercise 8**:
# 
# * The shape of a vector is `(p, )`
# * The shape of a matrix is `(n, p)`
# * The shape of a tensor is `(n, p, q, ...)` but where is this useful?
# 
# Images usually can be thought of as matrices where every entry corresponds to a pixel value.
# These pixel values have three "channels", Red-Green and Blue if the image is in colours.
# Let's check. 
# 
# Use `plt.imread` to load `img/pandas.jpg` and check the shape.
# 
# We will come back to this when we use neural networks to handle images.

# In[ ]:


import matplotlib.pyplot as plt

%matplotlib inline

# In[11]:



import matplotlib.pyplot as plt

img = plt.imread('img/pandas.jpg')
print(img.shape)  # Likely (height, width, 3)

plt.imshow(img)
plt.show()


# **Exercise 9**: Use matplotlib's method [plt.imshow()](https://matplotlib.org/api/_as_gen/matplotlib.pyplot.imshow.html) to view the image you loaded.

# In[12]:



print(b[0, 0])


# ## Indexing
# **Exercise 10**: Get the first element of array $b$:
# 

# In[13]:



print(b[0, 0])


# **Exercise 11**: Get the first row of array $b$:

# In[14]:


print(b[0])

# **Exercise 12**: Get the third column of the array $b$ (remember we are indexing from zero!):

# In[15]:


b_reshaped = b.reshape(3, 3)
print(b_reshaped[:, 2])  # Third column


# **Exercise 13**: 
# What would you expect the expression `b[[0,1]] = b[[1,0]]` to do?

# In[16]:


swaps the first two rows of b
