#!/usr/bin/env python
# coding: utf-8

# # Practical 3 - Generating, Stacking, Methods
# 

# In[ ]:


import numpy as np
import matplotlib.pyplot as plt

# ## Generating Arrays
# 
# One important NumPy skill is being able to generate synthetic data that allow you to test a hypothesis. The key methods for generating data can be split into two groups.
# 
# [Array creation](https://numpy.org/doc/stable/reference/routines.array-creation.html) (deterministic):
# - `np.linspace`
# - `np.arange`
# - `np.ones`
# - `np.zeros`
# - `np.eye`
# 
# [Random sampling](https://numpy.org/doc/stable/reference/random/index.html):
# - `np.random.rand`
# - `np.random.randint`
# - `np.random.randn`
# - `np.random.choice`
# 
# **Exercise 1**:  
# (a) Create a linearly spaced array of 100 numbers between 0 and 15 using `np.linspace`.    
# (b) Reshape the array into a $10\times10$ matrix.  
# (c) Subtract the mean of the array from every item  

# In[ ]:




# **Exercise 2:** Create a $1\times10$ array where every element is the number 5. 

# In[ ]:




# **Exercise 3:** Generate the numbers 1-10 using both `a = np.linspace(...)` and `b = np.arange(...)`. Check they are all equal using `all(a==b)`. 

# In[ ]:




# **Exercise 4**: Use [np.linspace](https://docs.scipy.org/doc/numpy/reference/generated/numpy.linspace.html) to create a range of 100 points between -1 and 3. Call that `x` then compute the function $y=\sin(\exp(-x^2))$ (use [np.sin](https://docs.scipy.org/doc/numpy-1.10.4/reference/generated/numpy.sin.html) and [np.exp](https://docs.scipy.org/doc/numpy/reference/generated/numpy.exp.html)) and display it using [plt.plot](https://matplotlib.org/api/_as_gen/matplotlib.pyplot.plot.html). 
# 
# You should now have an array `x` and an array `y`. 

# In[ ]:




# We can plot the two arrays as a line using `matplotlib`. If your two arrays are called `x` and `y` then `plt.plot(x,y);` will plot a graph of the resulting function:

# In[ ]:


plt.plot(x, y)

# **Exercise 6**: Generate 500 random points called `points` in 2D using `np.random.randn` (it should be of shape `(2, 500)`). Compute the mean over the row dimension. What is the shape of the mean?

# In[ ]:




# `np.random.randn` will sample points randomly, but centred around 0. The below code plots a scatter graph of the points you just generated, and, assuming the mean of the points is at `(0,0)`, highlights the mean in red:

# In[ ]:




# **Exercise 7**: Copy the above code and re-run it, but this time, set `mean = ...` by taking the mean over the rows.

# In[ ]:




# ## Stacking
# 
# Sometimes we may want to join arrays together along a particular axis. The `.stack` method helps us to do so. 
# 
# **Exercise 8**:
# Create the following two arrays:
# 
# $d = \left(\begin{array}{ccc}1&5&3\end{array}\right)$  
# $e = \left(\begin{array}{ccc}4&4&2\end{array}\right)$  
# 
# Use the .stack method to assign:
# * a two-row, three column array to `st0` using d and e.
# * a three-row, two column array to `st1` using d and e.

# In[ ]:



