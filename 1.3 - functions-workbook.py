#!/usr/bin/env python
# coding: utf-8

# # Introduction to Python Programming Practical Task

# ## ☑️Functions

# **Q1)** Create a function `sum_mult` that takes 3 numbers as input (ie, three parameters). Where it multiplies the `total` of the first 2 numbers by the third number. 
# 
# - When testing it's good to think about as wide a range of inputs as possible, check that the code still gives what you expect with negative numbers and zero(s).

# In[2]:


#add your code below

def sum_mult(a, b, c):
    result = (a + b) * c
    return result


# In[3]:


sum_mult(5, 6, 7) # Try with other parameters

# **Example1:** You have been given the below code.
# 
# This section illustrates how a user may try to use a function in an unintended way. To overcome such situations you have been given the below code for the function `error_catching`. As you can see this function will display **'Only numbers should be used. Please try again.'** if any of the parameters is a string.

# In[ ]:


def error_catching(a, b, c):
    if (type(a) == str) or (type(b) == str) or (type(c) == str):
        result = 'Only numbers should be used. Please try again.'
    else:
        result = (a + b) * c
    
    return result

# In[ ]:


print(error_catching(5, 6, 'seven'))

# **Make sure you run the following code cell before you attempt any of the questions - this will load from the file `data.py` a list of 14 names**

# In[ ]:


from data import names_list

# It's always a good idea to have a quick look at any data we have been provided with. Let's look at the first 5 names in `names_list` and the last 5 names:

# In[ ]:


print(names_list[0:5])
print(names_list[-5:])

# **Example2:** You have been given the below code.
# 
# This section illustrates a function called `unique` which takes a `list` and returns a `set()` of the unique values in that list:
# 
# **Hint:** While picking parameter names, avoid using `list` as a parameter name, because it's already used by Python; give the parameter a different name, such as `user_list`

# In[ ]:


def unique(user_list):    
    
    result = set(user_list)
    
    return result

# Call `unique()` function using `names_list`:

# In[ ]:


print(unique(names_list))

# **Q2)** Now create a function to calculate how many values in a `list` are duplicated. Recall that `len()` will give the length of a `list` or `set`
# 
# - Create a function called `duplicate_count` which should return the number of duplicate values in a list.
# - Call the `unique()` function within the `duplicate_count()` function.
# - Also, remember to avoid using a parameter name which has been used as a variable name elsewhere.

# In[5]:



def unique(user_list):
    result = set(user_list)
    return result


# Test your code using `names_list`.

# In[ ]:


duplicate_count(names_list)

# **Example3:** You have been given the below code for the function called `names_dict`, which takes a `list` and returns a `dictionary` where:
# - There is a `key` for each unique first character found in the list.   
# - The `values` are a list of the entries which begin with the character used for the `key`.
# - The lists of entries are ordered alphabetically.

# We will build up `names_dict` function step-wise below. The below function takes a list of strings (eg, names) and returns a list of unique, first characters of those names, `keys`.  Test it using the list provided.

# In[ ]:


def names_dict(names):
    first_chars = []
    
    for name in names:
        first_chars.append(name[0])
    
    keys = set(first_chars)
    keys = sorted(keys)
    
    return keys


# In[ ]:


list(names_dict(names_list))

# **Q3)** Copy your code for `names_dict` from above to the cell below and expand it:
# - Creating a dictionary where the keys are the letters in the list `keys`, and the values are lists of names that begin with that letter. 
# - Again, test your code using `test_list`.

# **See below example of what the expected output should look like:** 
# <code>
# {'A': ['Alan', 'Adrian'],
#  'C': ['Charlene', 'Carol', 'Clive', 'Colin'],
#  'D': ['Donald'],
#  'G': ['Grace', 'Gillian'],
#  'J': ['Jenna'],
#  'L': ['Lindsey', 'Lindsey', 'Lindsey'],
#  'R': ['Ricky']}
# </code>

# In[ ]:


#add your code below



# In[ ]:


names_dict(names_list)

# **Q4)** Copy your code for `names_dict` from above to the cell below and amend it so that each list of names is ordered alphabetically.
# - Again, test your code using `test_list`.

# In[ ]:


#add your code below


# In[ ]:


names_dict(names_list)
