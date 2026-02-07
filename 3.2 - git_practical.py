#!/usr/bin/env python
# coding: utf-8

# # Git Practical Exercise
# 

# ### Configure Git CLI
# - set user.name
# - set user.email
# - set init.defaultBranch to main

# In[8]:


%%bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --global init.defaultBranch main



# ###  1. Create remote repository
# Create a new private repository locally called `cspark-demo` that we will reference as remote repository. 

# In[9]:


%%bash
mkdir cspark-demo
cd cspark-demo
git init --initial-branch=main


# ### 2. Clone this repository into `local_repo`.

# In[13]:


%%bash
git clone <git-practical-exercise/practicals/cspark-demo/.git/> local_repo
cd local_repo



# ### 3. Create a new folder inside your version of `cspark-demo` called `git_exercise`.
#   - Add a file inside this folder called `test.py`. Add a print statement inside `test.py` to print "Hello World".
#   - Use `git status` and `git diff` to see the status of your repository. 

# In[15]:


%%bash
mkdir git_exercise
echo 'print("Hello World")' > git_exercise/test.py
git status
git diff


# ## 4. Stage and commit your changes and then push them to the remote repository.
#   - Make sure your commit messages are clear, short and self explanatory.

# In[ ]:


%%bash
# stage your change

# Commit your changes

# Push to remote


# ### 5. Create a branch
# Create a branch and checkout. Now change the code inside `test.py` (using the web interface) so that instead of `print("Hello world")` it contains a function named hello that takes a `student_name` string and returns a `"Hello <student_name>"` string message. The user should provide the `student_name` value using `input()`. After making these changes, add and commit them to the branch.

# In[ ]:


%%bash

# Create a branch

# Make function updates


# Stage and commit changes


# Publish the branch


# ### 6.Generate Patch
# Patch in Git describes all the changes by each line between two commits. Similar to Pull request or Merge request, a patch shows the difference between the two branches or commits.
# 
# Generate a patch for your `function_update` branch.

# In[ ]:


%%bash
# generate patch by
# 1. checkout `main`
# 2. run git diff main..<branch>



# ### diff
# `git diff` shows the difference betwee two commits. In this case we compare two commits from two different branches. The output first shows the commit details being compared.
# 
# ```
# diff --git a/git_exercise/test.py b/git_exercise/test.py
# index eb44e66..3359ca4 100644
# --- a/git_exercise/test.py
# +++ b/git_exercise/test
# ```
# The next line shows a summary statistics:
# 
# ```
# @@ -1 +1,3 @@
# ```
# indicates that same file in second branch has 3 lines.  After this, the actual code line changes are displayed. .py

# ### 6. Merge the branch
# If all the changes look as expected (equivalent of code review), merge your branch into `main`.

# In[ ]:


%%bash
# Merge branch into main

# push changes to remote

