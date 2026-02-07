#!/usr/bin/env python
# coding: utf-8

# # Introduction to Python Programming Practical Task

# ## ☑️Conditional Expressions

# - Make sure you run the following code cell before you attempt any of the questions
# - This will create `my_age` and `min_age` variables. These will be referenced during following questions

# In[1]:


my_age = 10
min_age = 18

print(my_age)
print(min_age)

# **Q1)** Write an expression that prints **'You are not allowed in'** if `my_age < min_age`: Also add an `else` statement, that prints **'Welcome'**

# In[2]:


if my_age < min_age:
    print('You are not allowed in')
else:
    print('Welcome')


# **Q2)** Copy your code from above to the cell below, then do the following:
# 
# - Add a second `print()` statement to be executed if `age < min_age`, which uses string formatting to print **'Come back in `<x>` years'**, where `<x>` is the difference between `min_age` and `my_age`
# - You can make use of `f-strings` or the `.format()` method while creating the `print()` statement

# In[3]:


if my_age < min_age:
    print('You are not allowed in')
    years_left = min_age - my_age
    print(f'Come back in {years_left} years')
else:
    print('Welcome')




# ## Iteration - for loops

# - Make sure you run the following code cell before you attempt any of the questions
# - This will create `ages`, `names` and `details` variables. These will be referenced during following questions

# In[6]:


ages = [17, 22, 14, 55, 23, 19, 16, 21, 33, 42, 25]
names = ['John', 'Mandy', 'Siri', 'Robert', 'Saul', 'Paulina', 'Fay', 'Mahmood', 'Ben', 'Angela', 'Vicky']
details = list(zip(names, ages))

# You don't need to worry about understanding the code above. The outcome is three variables:
# 
# - `ages`: a list of ages
# - `names`: a list of names. Each of the people's names have their ages shown in `ages`, and in the same order
# - `details`: a list of tuples, as can be seen by running the cell below

# In[ ]:


details

# **Example1:** You have been given the below code that counts the number of elements in `ages` list. This is a step-by-step process where you:
# - First create a counter, say variable `counter`, and set its value to `0` 
# - Then use a `for` loop to iterate through the list `ages`, incrementing `counter` on each loop by `1`  
# - At the end, `print` the statement **'The number of ages in the list is `<your result>`**, where `<your result>` is the new value of `counter`
# - You can make use of `f-strings` or the `.format()` method while creating the `print()` statement

# In[ ]:


counter = 0

for age in ages:
    counter = counter + 1

print(f'The number of ages in the list is {counter}')

# **Example2:** You have been given the below code that use a `for` loop to iterate through each tuple in `details` list
# - If the `age` value in tuple is less than `min_age`, print **'`<name>` is too young'**
# - `<name>` is the `name` value appearing in the tuple

# In[ ]:


details

# In[ ]:


min_age = 18

for person in details:
    if person[1] < min_age:
        print(f'{person[0]} is too young')


# **Q3)** Copy your code from above into the cell below: 
# 
# - Create a variable, `number`, before the `for` loop and set its value to `0`
# - Next, add a further statement to the `for` loop to count the number of people who are not too young (this is captured by the variable `number`)
# - `print` a final statement **'The number of people who can attend is `<number>`'**
# - you can make use of `f-strings` or the `.format()` method while creating the `print()` statement

# In[9]:


number = 0  # counts eligible people (age >= min_age)

for person in details:
    if person[1] < min_age:
        print(f'{person[0]} is too young')
    else:
        number = number + 1  # or: number += 1

print(f'The number of people who can attend is {number}')


# **Example3:** You have been given the below code that prints out a single list of those who are too young and those who aren't. This is a step-by-step process where you: 
# 
# - Create two empty lists called `refused` and `inside` respectively
# - Then loop through `details` and use `.append()` to add the person's `name` to `refused` list if they are too young, and to `inside` list otherwise. (See the Introduction to Python lessons if you want to refresh your memory of `.append()`)
# - `Print` out both lists

# In[10]:


refused = []
inside = []

for person in details:
    if person[1] < min_age:
        refused.append(person[0])
    else:
        inside.append(person[0])

print(inside)
print(refused)

# **Q4)** `len()` function can be used to calculate the number of people in the  `inside` and `refused` lists.
# 
# - Now calculate the percentage of all people who are in `inside` list
# -`Print` the statement **'x% of people are inside'**. (See the Introduction to Python lessons if you want to refresh your memory of `len()` function)
# - you can make use of `f-strings` or the `.format()` method while creating the `print()` statement

# In[11]:


# Assuming you have just built 'inside' and 'refused' as in Example 3
total_people = len(details)
percent_inside = (len(inside) / total_people) * 100
print(f'{percent_inside}% of people are inside')


# **Q5)** As you can see,the above result doesn't look very reader-friendly! 
# 
# - Use `round()` function to print out the result again, but only to one decimal place
# - see the Introduction to Python lessons if you want to refresh your memory on `round()` function

# In[12]:


total_people = len(details)
percent_inside = (len(inside) / total_people) * 100
print(f'{round(percent_inside, 1)}% of people are inside')


# **Q6)** Make sure you run the following code cell before you attempt any of the questions.
# - It sets the capacity of a venue, `capacity` to the value `5`, and creates an empty list, `reserves`, for those who are eligible, ie, over `min_age`, but for whom there is not enough room

# In[ ]:


capacity = 5
reserves = []

# Copy the code block from above **Example3:** to the cell below and update it so that:
# 
# - if the `age` is `>= min_age` but `len(inside) >= capacity`, then `.append()` the `name` to the `reserves` list, otherwise `.append()` the `name` to the `inside` list
# - if they are too young: `age` is `< min_age` use `.append()` to add the person's `name` to `refused` list 
# - Print out all three lists, ie, `inside`, `reserves` and `refused`

# **use the structure below as a guide while formulating your answer**
# 
# ```python
#     
#     for <statement>:
#         if <statement>:
#             if <statement>:
#                 .....
#             else:
#                 .....
#         else:
#             .....
# 
#     print(.....)
#     print(.....)
#     print(.....)
# 
# ```

# In[13]:



capacity = 5
reserves = []

# Start again from scratch for clarity:
refused = []
inside = []

for person in details:
    name = person[0]
    age = person[1]

    if age < min_age:
        refused.append(name)
    else:
        if len(inside) >= capacity:
            reserves.append(name)
        else:
            inside.append(name)

print('Inside:', inside)
print('Reserves:', reserves)
print('Refused:', refused)

# In[ ]:



