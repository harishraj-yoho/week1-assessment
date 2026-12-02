#!/usr/bin/env python
# coding: utf-8

# # EMployee data analysis 
# ## Chennai records

# In[5]:


import pandas as pd
df = pd.read_csv("../data/employee.csv")
print(df.head())


# In[6]:


get_ipython().run_line_magic('timeit', 'df.iloc[:,-1].eq("Chennai").sum()')

