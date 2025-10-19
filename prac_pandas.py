# import pandas as pd
# #creating a data frame

# data = {'col1': [1,2,3,4,5],
#         'col2': [6,7,8,9,10],
#         'col3': ['A','B','C','D','E']}
# df = pd.DataFrame(data)
# print("original DataFrame:")
# print(df)

# #selecting a particular column
# print("selecting a particular column:")
# print(df['col1'])  # selecting col1
# print(df[['col1', 'col2']])  # selecting multiple columns

# #selecting a particular row
# print("selecting a particular row:")
# print(df.iloc[2])  #here iloc is used to select rows by index
# print(df.iloc[1:4])  # selecting rows by index range
# print(df.loc[0])  # selecting row by label (if index is set)

# #selecting a particular cell
# print("selecting a particular cell:")
# print(df.at[2, 'col3'])  # selecting cell at row index 2 and column 'col3' here at is used to access a single value for a row/column label pair
# print(df.iat[1, 1])  # selecting cell at row index 1 and column index 1 here iat is used to access a single value for a row/column pair by integer position

# #adding a new column
# print("adding a new column:")
# df['col4'] = [11, 12, 13, 14, 15]
# print(df)
# #adding a new row
# print("adding a new row:")
# # new_row = {'col1': 6, 'col2': 16, 'col3': 'F', 'col4': 20}
# # df = df.append(new_row, ignore_index=True) #here ignore_index=True is used to reset the index after appending
# # print(df)

# import pandas as pd

# # Example existing DataFrame
# df = pd.DataFrame({'Name': ['Alice', 'Bob'], 'Age': [25, 30]})

# # New row to add
# new_row = {'Name': 'Charlie', 'Age': 35}

# # Convert new row to DataFrame and concatenate
# df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
# print(df)


# #deleting a column
# print("deleting a column:")
# df.drop('col4', axis=1, inplace=True)  # axis=1 indicates column
# print(df)

# #deleting a row
# print("deleting a row:")
# df.drop(5, axis=0, inplace=True)  # axis=0 indicates row
# print(df)
# #renaming columns
# print("renaming columns:")
# df.rename(columns={'col1': 'Column1', 'col2': 'Column2'}, inplace=True)
# print(df)

# #sorting the DataFrame
# print("sorting the DataFrame:")
# df.sort_values(by='Column1', ascending=False, inplace=True) # sorting by 'Column1' in descending order
# print(df)

# #filtering the DataFrame
# print("filtering the DataFrame:")
# filtered_df = df[df['Column2'] > 7]  # filtering rows where 'Column2' is greater than 7
# print(filtered_df)

# import numpy as np
# df.loc[1,'col1'] =np. nan #column 'col1' at index 1 is set to NaN
# df.loc[3,'col3']= np.nan
# print("DataFrame with NaN values:")
# print(df)

# df['col1'].fillna(45,inplace=True)  # filling NaN in 'col1' with 45 
# df['col3'].fillna('5', inplace=True)  # filling NaN in 'col3' with 'Unknown'
# print("DataFrame after filling NaN values:")
# print(df)


# df.dropna(inplace=True)  # dropping rows with any NaN values
# print("DataFrame after dropping rows with NaN values:")
# print(df)


#13/08/2025

# What is Pandas in Python and why is it used? Give me example it?
# What is Pandas in Python?
# Pandas is an open-source Python library used for data analysis and manipulation.

# Built on top of NumPy.

# Provides fast, flexible, and easy-to-use data structures.

# Main data structures:

# Series → 1D labeled array

# DataFrame → 2D labeled table

# Why is Pandas used?
# Pandas is used because it makes working with structured data easy and efficient:

# Read/Write data from multiple sources (CSV, Excel, SQL, JSON, etc.).

# Data cleaning (handling missing values, duplicates, formatting).

# Data filtering and selection (like SQL queries).

# Data analysis (grouping, aggregation, statistics).

# Data transformation (merge, join, reshape, pivot).

# Time series analysis (dates, resampling).

# import pandas as pd

# # Creating a DataFrame from a dictionary
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie'],
#     'Age': [25, 30, 35],
#     'Salary': [50000, 60000, 70000]
# }

# df = pd.DataFrame(data)

# print("DataFrame:")
# print(df)

# # Selecting a column
# print("\nNames column:")
# print(df['Name'])

# # Filtering data
# print("\nEmployees with Age > 28:")
# print(df[df['Age'] > 28])


# # What is the difference between a Pandas Series and a Pandas DataFrame? Can give me example it??
# # Pandas Series
# # Definition: A 1-dimensional labeled array that can hold data of any type (integer, string, float, etc.).

# # Like: A single column in Excel or a single list with labels.

# import pandas as pd

# # Creating a Series
# s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])
# print("Pandas Series:")
# print(s)

# # Pandas DataFrame
# # Definition: A 2-dimensional labeled data structure with rows and columns.

# # Like: A table in Excel or a SQL database.

# # Creating a DataFrame
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie'],
#     'Age': [25, 30, 35],
#     'Salary': [50000, 60000, 70000]
# }

# df = pd.DataFrame(data)
# print("\nPandas DataFrame:")
# print(df)


# # How can you create a Pandas Series from a list, NumPy array, and dictionary? Can give me example??
# # creating a series from a list
# import pandas as pd

# # From Python list
# list_data = [10, 20, 30, 40]
# s1 = pd.Series(list_data, index=['a', 'b', 'c', 'd'])

# print("Series from List:")
# print(s1)

# #creating a series from a numpy array
# import numpy as np

# # From NumPy array
# array_data = np.array([5, 10, 15, 20])
# s2 = pd.Series(array_data, index=['x', 'y', 'z', 'w'])

# print("\nSeries from NumPy Array:")
# print(s2)

# #creating a series from a dictionary
# # From dictionary
# dict_data = {'apple': 100, 'banana': 80, 'cherry': 120}
# s3 = pd.Series(dict_data)

# print("\nSeries from Dictionary:")
# print(s3)

# # How do you create a Pandas DataFrame from different data structures?can give me example??
# #from dictionary of list

# import pandas as pd

# data = {
#     'Name': ['Alice', 'Bob', 'Charlie'],
#     'Age': [25, 30, 35],
#     'Salary': [50000, 60000, 70000]
# }

# df1 = pd.DataFrame(data)
# print("DataFrame from Dictionary of Lists:")
# print(df1)

# #form list of list
# data = [
#     ['Alice', 25, 50000],
#     ['Bob', 30, 60000],
#     ['Charlie', 35, 70000]
# ]

# df2 = pd.DataFrame(data, columns=['Name', 'Age', 'Salary'])
# print("\nDataFrame from List of Lists:")
# print(df2)

# #from dic of series

# s1 = pd.Series(['Alice', 'Bob', 'Charlie'])
# s2 = pd.Series([25, 30, 35])

# df3 = pd.DataFrame({'Name': s1, 'Age': s2})
# print("\nDataFrame from Dictionary of Series:")
# print(df3)

# #from numpy as np
# import numpy as np

# array_data = np.array([
#     ['Alice', 25, 50000],
#     ['Bob', 30, 60000],
#     ['Charlie', 35, 70000]
# ])

# df4 = pd.DataFrame(array_data, columns=['Name', 'Age', 'Salary'])
# print("\nDataFrame from NumPy Array:")
# print(df4)

# # How do you convert a Series into a DataFrame?can give me example??
# import pandas as pd
# a = pd.Series([10,20,30], index = ['a','b','c'])
# print(a)
# b = pd.DataFrame(a,columns = ['num'])
# print(b)

# #how do u add a new column to dataframe
# import pandas as pd
# df = pd.DataFrame({'Name': ['kavya'],
#                   'Age': [25]})
# df['job']=['software']
# print(df)

# #remove column from dataframe
# df = df.drop(['job'], axis = 1)
# print(df)

# #remove a row from dataframe
# df = df.drop([0], axis =0)
# print(df)

# # How do you filter rows in a DataFrame based on a condition? Can give me example??
# import pandas as pd

# # Create a DataFrame
# df = pd.DataFrame({
#     'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#     'Age': [25, 30, 35, 40],
#     'Salary': [50000, 60000, 70000, 80000]
# })

# # Filter rows where Age > 30
# filtered_df = df[df['Age'] > 30]

# print(filtered_df)

# # How do you insert 2D data (list of lists or NumPy array) into a DataFrame?can give me example??
# import pandas as pd

# # 2D list
# data = [
#     ['Alice', 25, 50000],
#     ['Bob', 30, 60000],
#     ['Charlie', 35, 70000]
# ]

# # Create DataFrame
# df = pd.DataFrame(data, columns=['Name', 'Age', 'Salary'])

# print(df)

# #using numpy array
# import numpy as np

# # 2D NumPy array
# array_data = np.array([
#     ['Alice', 25, 50000],
#     ['Bob', 30, 60000],
#     ['Charlie', 35, 70000]
# ])

# # Create DataFrame
# df = pd.DataFrame(array_data, columns=['Name', 'Age', 'Salary'])

# print(df)



# 16/08/2025
#How can you remove duplicate rows from a pandas dataframe? give example

# import pandas as pd
# data = {
#     'Name': ['Alice','Bob','Alice','charlie','Bob'],
#     'Age': [25,30,25,35,40],
#     'City': ['NY','LA','NY','SF','LA']
# }
# df = pd.DataFrame(data)
# print("Original DataFrame:")
# print(df)

# #remove duplicate rows
# df_no_duplicates = df.drop_duplicates()


# print("removing duplicates:")
# print(df_no_duplicates)

#what is the difference between loc[] and iloc[] in pandas ? give me example
#loc[]--Access rows and columns by labels(names/index values)
#iloc[]--Access rows and columns by integer position(like list indexing)

# import pandas as pd

# # Sample DataFrame
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#     'Age': [25, 30, 35, 40],
#     'City': ['NY', 'LA', 'SF', 'TX']
# }
# df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])

# print("DataFrame:")
# print(df)

# #using iloc[]
# print(df.loc['a']) #gets only single index value

# print(df.loc[['a','c'],['Name','Age']])


# #using iloc[]
# # Get row at position 1 (second row)
# print(df.iloc[1])

# #Get Name and Age columns for rows at position 0 and 2
# print(df.iloc[[0, 2], [0, 1]])

# #how to drop columns
# df = df.drop('Age',axis = 1)
# #how to remove rows
# df = df.drop('a', axis = 0)

# how to remove duplicated values(doubt)
# import pandas as pd
# data = pd.DataFrame({
#     'Name' : ['Yum','yum','Alice','yum'],
#     'Age': ['25','25','35','25'],
#     'place': ['hyd','hyd','vij','hyd']
# })

# df = pd.DataFrame(data)
# print(df)
# print(df.duplicated())
# print(df)

# #how can duplicated remove
# df = df.drop_duplicates()
# print(df)

# #how to find missing values example?
# import pandas as pd
# import numpy as np
# data = {'A':[1,2,np.nan,4],
#         'B': [5,np.nan,np.nan,8],
#         'C': [9,10,11,12]}
# df = pd.DataFrame(data)
# print(df)

# #check for missing values
# print(df.isnull())

# #count missing values per column
# print(df.isnull().sum())
# #total missing values in the datagrame?
# print(df.isnull().sum().sum())

# print(df)

# #fill missing values with 0
# df_filled = df.fillna(0)
# print(df_filled)

# #or drop rows missing values
# df_dropped_rows = df.dropna()
# print(df_dropped_rows)

# #how to use conditional statements to filter data in a dataframe
# import pandas as pd
# data = {'col': [1,2,3,4,5],
#         'col2':[10,20,30,40,50],
#         'col3': [ 'A','B','C','D','E']}
# df = pd.DataFrame(data)
# print(df)

# #select rows where col1 is greater than 3
# df_filtered = df[df['col2'] > 20]
# print(df_filtered)

# #select rows where col3 is A
# df_filtered_A = df[df['col3'] == 'A']
# print(df_filtered_A)


# #select rows with multiple conditions | and operator
# df_filtered_multiple = df[(df['col1'] > 2)] | (df['col3'] == 'B')
# print(df_filtered_multiple)

#how to use .loc and .iloc for selecting data in a DataFrame
# import pandas as pd
# data = {'sid': [100,20,101,102],
#         'age': [30,20,40,40],
#         'names': ['raju','mahesh','kavya','divya']}
# df = pd.DataFrame(data, index = [1,2,3,4])
# print(df)

# #using .loc (label based indexing)
# #select a single row by label
# print(df.loc[1])

# #select multiple rows by labels
# print(df.loc[[2,4]])

# #select row and column by labels
# print(df.loc[2:4, ['sid','age']]) #2:4-- begin 2, end: 4-1 = 3==sid,names

# #using iloc(integer-location based indexing)
# #select a single row by integer position
# print(df.iloc[2])

# #select multiple rows by integer positions
# print("\nselect rows at integer positions 0 and 4 using .iloc")
# print(df.iloc[[0,4]])

# #select rows and columns by integer positions
# print(df.iloc[1:4,0:2]) #slicing 0 --first column, 2,1 --1 second column



#  16/08/2025
#How can you remove duplicate rows from a pandas dataframe? give example

import pandas as pd
data = {
    'Name': ['Alice','Bob','Alice','charlie','Bob'],
    'Age': [25,30,25,35,40],
    'City': ['NY','LA','NY','SF','LA']
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

#remove duplicate rows
df_no_duplicates = df.drop_duplicates()


print("removing duplicates:")
print(df_no_duplicates)

# what is the difference between loc[] and iloc[] in pandas ? give me example
# loc[]--Access rows and columns by labels(names/index values)
# iloc[]--Access rows and columns by integer position(like list indexing)

import pandas as pd

# Sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['NY', 'LA', 'SF', 'TX']
}
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])

print("DataFrame:")
print(df)

#using iloc[]
print(df.loc['a']) #gets only single index value

print(df.loc[['a','c'],['Name','Age']])


#using iloc[]
# Get row at position 1 (second row)
print(df.iloc[1])

#Get Name and Age columns for rows at position 0 and 2
print(df.iloc[[0, 2], [0, 1]])

#how to drop columns
df = df.drop('Age',axis = 1)
#how to remove rows
df = df.drop('a', axis = 0)

#how to remove duplicated values
import pandas as pd
data = pd.DataFrame({
    'Name' : ['Yum','yum','Alice','yum'],
    'Age': ['25','25','35','25'],
    'place': ['hyd','hyd','vij','hyd']
})

df = pd.DataFrame(data)
print(df)
print(df.duplicated())
print(df)

#how can duplicated remove
df = df.drop_duplicates()
print(df)

#How do you store a Pandas DataFrame in a CSV file? Can give me example??
#how dataframe store in csv
import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'Address': ['New York', 'San Francisco', 'Los Angeles']
}
df = pd.DataFrame(data)
print(df)

#store dataframe in csv file
df.to_csv("students.csv", index=False)
print(df)
print("csv file saved successfully")

#How do you store a Pandas DataFrame in an Excel file? Can give me example??
#how to store dataframe in excel
df.to_excel("students1.xlsx", index= False)
print(df)
print("excel file saved successfully")

#How do you store a Pandas DataFrame in a TXT file?can give me example?? 
#save as text file with tab delimiter
df.to_csv("students2.txt",sep = "\t",index = False)
print(df)

#How can you store a Pandas DataFrame as a PDF file?how can read for pdf??
# !pip install tabula -py
# import tabula as tb 
# import pandas as pd
# tables = tb.read_pdf("/content/Kavya Resume.pdf", pages = "all")
# df = tables[1]
# print(df)
# print(df.info())

#How can you filter rows in Pandas based on a single condition?can give me example??
import pandas as pd
data = {'col1': [1,2,3,4,5],
        'col2':[10,20,30,40,50],
        'col3': [ 'A','B','C','D','E']}
df = pd.DataFrame(data)
print(df)

#select rows where col1 is greater than 3
df_filtered = df[df['col2'] > 20]
print(df_filtered)

#select rows where col3 is A
df_filtered_A = df[df['col3'] == 'A']
print(df_filtered_A)

#How can you filter rows in Pandas based on multiple conditions?can give me example??
df_filtered_multiple = df[(df['col1'] > 2) | (df['col3'] == 'B')]
print(df_filtered_multiple)

#How can you select specific columns from a DataFrame? Can give me example??
import pandas as pd

# Sample DataFrame
data = {
    'Name': ['Kavya', 'chintu', 'Anu'],
    'Age': [25, 28, 22],
    'Marks': [90, 85, 95]
}
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Select specific columns: Name and Marks
selected_columns = df[['Name', 'Marks']]
print("\nSelected Columns:")
print(selected_columns)

#How do you reset the index of a Pandas DataFrame? Can give me example??
import pandas as pd
import numpy as np

# Sample DataFrame with custom index
data = {
    'Name': ['Anee', 'rhea', 'Anu'],
    'place': ['hyd', 'vizag', 'delhi']
}
df = pd.DataFrame(data, index=[101, 105, 110])

print("Original DataFrame with custom index:")
print(df)

# Reset the index
df_reset = df.reset_index(drop=True)  # drop=True means don't keep old index as a column
print("\nDataFrame after resetting index:")
print(df_reset)

#How do you check for missing values in a Pandas DataFrame?can give me example??
data = {
    'Name': ['Anee', 'rhea', np.nan],
    'place': ['hyd', np.nan, 'delhi']
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
# Check for missing values (True = Missing)
print("\nMissing value locations (True = Missing):")
print(df.isnull())

# Count missing values per column
print("\nCount of missing values in each column:")
print(df.isnull().sum())

#How can you fill missing values in Pandas?can give me example??
data = {
    'Name': ['Anee', 'rhea', np.nan],
    'place': ['hyd', np.nan, 'delhi']
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# Fill NaN with a specific value (e.g., 0)
df_fill = df.fillna(0)
print("\nFill missing values with 0:")
print(df_fill)

# # Fill missing values in "Age" column with mean
# df['Name'] = df['Name'].fillna(df['Name'].mean())

# # Fill missing values in "Marks" column with median
# df['place'] = df['place'].fillna(df['place'].median())

# print("\nFill with mean/median:")
# print(df)



