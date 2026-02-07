#!/usr/bin/env python
# coding: utf-8

# # Further Pandas Practical Task

# In[ ]:


import pandas as pd
import numpy as np

# ## ☑️ Task 1: pivot, pivot_table and melt. 

# In[ ]:


df = pd.read_csv('data/countries.csv', decimal=",")
df.head()

# Note that there are some missing values - we'll need to keep that in mind during our analysis.  
# 
# **Question 1** : Create a `pivot_table` which shows the `sum` of `Population` and `Area (sq. mi.)` for each `Region`.

# In[ ]:




# **Question 2** : Use `melt` to create a DataFrame where all of this information is shown in three columns, called `Country`, `Metric` (containing the variable name) and `Measurement` (containing the value for that given variable for the given country). The resulting DataFrame should have 4313 rows.

# In[ ]:




# **Question 3** : Create a subset of the melted DataFrame containing only data for Afghanistan, with the `Country` column removed and `Metric` as the index (using `.set_index('Metric')`).
# 
# *Hint: examine the country values if you are having trouble filtering the DataFrame.*

# In[ ]:



