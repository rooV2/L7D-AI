#!/usr/bin/env python
# coding: utf-8

# # Practical 2 - Slicing, Broadcasting, Modifying
# 
# **Exercise 1**: Load in the `numpy` library (with alias `np`)

# In[ ]:


# import the library


# 
# **Exercise 2**: Create an array:
# 
# `a = [0, 1, 2, 3, 4, 5, 6]`
# 
# Get a list of the first, second, and fifth elements of `a` using a list index (remember to index from zero!).

# In[ ]:


# create and display the array


# **Exercise 3**: Get the size of `a` using the `.size` attribute. 
# 
# Create two new arrays that are the first and second half of `a` (hint: you can't use `float`s to index arrays).

# In[ ]:


# create and display the array


# **Exercise 4**: The modulo operator `a % b` divides `a` by `b`, and returns the remainder. For example, `10 % 3 = 1` because `10/3 = 3 remainder 1`. 
# 
# Use the modulo operator to make a mask for array `a` which is `True` for elements that are even.

# In[ ]:


# create and display the array


# ## Slicing 
# 
# **Exercise 5**: Get a list `[2,3,4]` from the array `[1,2,3,4,5,6]` using a slice:

# In[ ]:


# create and display the array


# **Exercise 6**: Get the last element of the array.

# In[ ]:




# **Exercise 7**: What would you expect `a[:2]` to return?

# In[ ]:




# **Exercise 8**: How about `a[2:]`?

# In[ ]:




# **Exercise 9**: You can also include slices with a *step*. The syntax is: `a[start, stop, step]`. 
# For instance, 
# ```
# a = np.array([1,2,3,4,5,6])
# a[2:6:3]
# ```
# Will get the range `2:6` and return every 3rd item. Try it out.

# In[ ]:




# **Exercise 10**: Another useful operator is `::`. Try out `a[::2]` to see what it does. 

# In[ ]:




# With the operator `::`, we used the syntax introduced in the previous exercise, with:
# - start not specified, so it defaults to the beginning of the array.
# - stop not specified, so it defaults to the end of the array.
# - step: The 2 in ::2 specifies the step value, which means that elements are selected with a step of 2. This means it will include every second element from the original array a, starting from the first element.
# 

# **Exercise 11**: Create a 2D array `b` corresponding to the matrix:
# 
# $b = \left(\begin{array}{ccccc}1&2&3&4&5\\5&4&3&2&1\end{array}\right)$

# In[ ]:


b = np.array([[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]])
b

# **Exercise 12**: Create a new array from every other column of the array `b`. 

# In[ ]:




# **Exercise 13**: Create an array of every third element in `b` that's greater than 2.

# In[ ]:




# **Exercise 14**: 
# Create two arrays:
#     
# $a = \left(\begin{array}{ccc}2&2&2\\3&3&3\end{array}\right)$,
# $b = \left(\begin{array}{ccc}1&1&1\\5&5&5\end{array}\right)$
# 
# Multiply the first row of `a` by the second row of `b`.

# In[ ]:




# ## Broadcasting 
# 
# **Exercise 15**: For the array     
# 
# $a = \left(\begin{array}{ccc}2&2&2\\3&3&3\end{array}\right)$,
# 
# Multiply every element by 5.

# In[ ]:




# **Exercise 16**: 

# In[ ]:


a = np.array([[1, 2, 3], [3, 2, 1]])

a.shape

# In[ ]:


b = np.array([[1, 2, 3, 4], [4, 3, 2, 1]])
b.shape

# Is `a*b` broadcastable? If so, over which dimension? What shape would the output be?
# 

# In[ ]:




# **Exercise 17**:

# In[ ]:


a = np.array([[1, 2], [3, 4], [5, 6]])

b = np.array([[1, 1]])

# Now is `a*b` broadcastable? If so what would be the shape of the output?

# In[ ]:




# **Exercise 18**:

# In[ ]:


a = np.array([[1, 2, 3], [4, 5, 6]])

b = np.array([[1, 1]])

# `a*b` will currently raise an exception due to broadcasting. Reshape `b` so that they can be broadcast together.

# In[ ]:




# In[ ]:


a = np.array([[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]])

# **Exercise 19**: Set the `1` in `a` to 0. 

# In[ ]:




# **Exercise 20**: The function `np.mean(a)` will return the `mean` of `a`. Get the mean of the first row of `a`.

# In[ ]:




# **Exercise 21**: Subtract the mean of the first row of `a` from the second row.
# 

# In[ ]:




# **Exercise 22**: Set all the elements of `a` to 1.

# In[ ]:



