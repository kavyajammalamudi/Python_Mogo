# #seaborn:
# #seaborn is a python library for creating statistical graphics.
# # it is built on top of matplotlib and closely integrated with pandas data structures.
# #seaborn provides a high-level interface for drawing attractive and informative statistical graphics.
# #category: 
# #Relational---------scatterplot,lineplot,relplot
# # Categorical-------barplot,countplot,boxplot,violinplot,stripplot,swarmplot
# # Distribution------histplot,kdeplot,rugplot
# # Matrix------------heatmap,clustermap,pairplot
# # Regression--------regplot,lmplot
# # Time Series-------tsplot


# #Relational plots: relationship between two variables
# #sns.scatterplot()--scatterplot
# #sns.lineplot()--lineplot
# #sns.relplot()--relational plot (flexible for different types of plots)

# #1.sns.scatterplot()--scatterplot:
# #Ascatter shows the relationship between two numerical variables by plotting points on an x-y axis.
# #each point = one observation in your dataset
# #x-axis--one varoiable
# #y-axis --another variable
# #color--optional, can be used to represent a third variable
# #size--optional, can be used to represent a fourth variable

# import pandas as pd                   # Import pandas for data handling (DataFrame creation and manipulation)
# import seaborn as sns                 # Import seaborn for advanced visualization
# import matplotlib.pyplot as plt       # Import matplotlib for additional plot customization (titles, labels, etc.)

# # Create a DataFrame with three columns: x, y, and category
# data = {"x": [1, 2, 3, 4, 5],         # X-axis values
#         "y": [2, 3, 5, 7, 11],        # Y-axis values
#         "category": ['A', 'B', 'A', 'B', 'A']}  # Category labels (used for coloring the scatter points)
# df = pd.DataFrame(data)               # Convert dictionary into a pandas DataFrame

# # Create a scatter plot using seaborn
# sns.scatterplot(data=df,              # Use df as the dataset
#                 x='x', y='y',         # Map 'x' column to x-axis and 'y' column to y-axis
#                 hue='category',       # Different colors for each category (A or B)
#                 size='y',             # Size of points depends on y values
#                 sizes=(20, 200),      # Minimum and maximum size of scatter points
#                 alpha=0.6)            # Transparency level of points (0 = invisible, 1 = opaque)

# plt.title("Scatter Plot Example")     # Add a title to the plot
# plt.xlabel("X-axis")                  # Label for the x-axis
# plt.ylabel("Y-axis")                  # Label for the y-axis
# plt.grid(True)                        # Display grid lines in the background
# plt.show()                            # Finally, display the scatter plot


# #example -2:
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# #create a dataframe
# data = {"total_bill":[10,20,30,45,50],
#         "tip":[1,2,3,4,5],
#         "day":["Sun","Mon","Tue","Wed","Thu"]}
# df = pd.DataFrame(data)
# print(df)
# # Create a scatter plot using seaborn
# sns.scatterplot(data=df, x='total_bill', y='tip', hue='day', size='tip', sizes=(20, 200), alpha=0.6) #here 'hue' is used to color the points based on the 'day' column, and 'size' is used to vary the size of the points based on the 'tip' column and alpha is used to set the transparency of the points.means 0.6 is 60% opaque.
# plt.title("Scatter Plot Example")  # Add a title to the plot
# plt.xlabel("Total Bill")
# plt.ylabel("Tip")  # Label for the y-axis
# plt.grid(True)
# plt.show()  # Finally, display the scatter plot

# #example-3: loading dataset in seaborn
# #seaborn has built-in datasets that can be loaded using sns.load_dataset()
# #here we will load the 'tips' dataset which contains information about restaurant tips
# import seaborn as sns
# #load sample dataset
# tips = sns.load_dataset("tips")  # Load the 'tips' dataset from seaborn's built-in datasets
# print(tips.head(2))  # Display the first two rows of the dataset
# print(tips.columns)  # Print the names of the columns in the dataset


# #scatter plot for the above dataset
# import seaborn as sns
# # Load the 'tips' dataset from seaborn's built-in datasets
# tips = sns.load_dataset("tips")  # Load the 'tips' dataset
# # Create a scatter plot using seaborn
# sns.scatterplot(x="total_bill", y = "tip", data=tips)
# plt.title("Scatter Plot of Total Bill vs Tip")  # Add a title to the plot
# plt.xlabel("Total Bill")  # Label for the x-axis
# plt.ylabel("Tip")
# plt.grid(True)  # Display grid lines in the background
# plt.show()  # Finally, display the scatter plot


# #2.sns.lineplot: A line plot shows the relationship between two numerical variables by connecting points with a line
# import seaborn as sns
# import matplotlib.pyplot as plt
# # Load the 'fmri dataset from seaborn's built-in datasets
# fmri = sns.load_dataset("fmri")
# print(fmri.head(2))  # Display the first two rows of the dataset
# print(fmri.columns)  # Print the names of the columns in the dataset
# # Create a line plot using seaborn
# sns.lineplot(x="timepoint", y="signal", hue="event", data=fmri)#here ax and y are the columns of the dataset and hue is used to color the lines based on the 'event' column and data is the dataset
# plt.title("Line Plot of FMRI Data")  # Add a title to the plot
# plt.xlabel("Timepoint")  # Label for the x-axis , timepoint is the time at which the signal was measured
# plt.ylabel("Signal")
# plt.grid(True)  # Display grid lines in the background
# plt.show()  # Finally, display the line plot


# #example:
# import pandas as pd
# #create dataset
# data = {"month": ["Jan", "Feb", "Mar", "Apr", "May"],
#         "sales": [200, 300, 400, 500, 600]}
# df= pd.DataFrame(data) # Create a DataFrame from the data dictionary
# # Create a line plot using seaborn
# sns.lineplot(x="month", y="sales", data=df)  # Map 'month' to x-axis and 'sales' to y-axis
# plt.title("Sales Over Months")  # Add a title to the plot
# plt.xlabel("Month")
# plt.ylabel("Sales")  # Label for the y-axis
# plt.grid(True)  
# plt.show()  # Finally, display the line plot

# #sns.relplot():General function for scatter/line plots
# #it can create both scatter and line plots based on the kind of data provided and argument kind
# import pandas as pd
# data = {"month": ["Jan", "Feb", "Mar", "Apr", "May"],
#         "sales": [200, 300, 400, 500, 600],
#         "profit": [50, 70, 90, 110, 130]}
# df = pd.DataFrame(data)  # Create a DataFrame from the data dictionary
# print(df)

# # Create a relational plot using seaborn
# import seaborn as sns
# import matplotlib.pyplot as plt
# sns.relplot(x="month", y="sales", hue="profit", kind="scatter", data=df)  # Create a scatter plot with 'month' on x-axis, 'sales' on y-axis, and color based on 'profit'
# plt.title("Relational Plot Example")  # Add a title to the plot
# plt.xlabel("Month")
# plt.ylabel("Sales")  # Label for the y-axis
# plt.grid(True)  # Display grid lines in the background
# plt.show()  # Finally, display the relational plot


# #or
# #scatt
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# data = {"month": ["Jan", "Feb", "Mar", "Apr", "May"],
#         "Sales": [200, 300, 400, 500, 600],
#         "Profit": [50, 70, 90, 110, 130]}
# df = pd.DataFrame(data)  # Create a DataFrame from the data dictionary
# print(df) 
# sns.relplot(data=df,x="Sales", y="Profit", kind="scatter", marker='o')  # Create a scatter plot with 'total_bill' on x-axis, 'tip' on y-axis, and color based on 'day'
# plt.title("Scatter Plot : Sales vs Profit")  # Add a title to the plot
# plt.show()  # Finally, display the scatter plot

# #or
# #line plt
# sns.relplot(data = df,x="Sales", y="Profit", kind="line", marker = 'o')  # Create a line plot with 'total_bill' on x-axis, 'tip' on y-axis, and color based on 'day'
# plt.title("Line Plot : Sales vs Profit")  # Add a title to the plot
# plt.show()  # Finally, display the line plot


# #2.Categorical plots: used to visualize categorical data
# #sns.barplot()--barplot
# #sns.countplot()--countplot
# #sns.boxplot()--boxplot
# #sns.violinplot()--violinplot
# #sns.stripplot()--stripplot
# #sns.swarmplot()--swarmplot


# #1.sns.barplot(): A bar plot shows the relationship between a categorical variable and a numerical variable by displaying bars for each category

# import pandas as pd
# #create a DataFFrame
# data = {"Day": ["Mon","Tue","Wed","Thu","Fri"],
#         "sales":[100, 200, 300, 400, 500]}
# df = pd.DataFrame(data)
# print(df)
# # Create a bar plot using seaborn
# import seaborn as sns
# import matplotlib.pyplot as plt
# sns.barplot(x="Day",y="sales",data = df) # Map 'Day' to x-axis and 'sales' to y-axis
# plt.title("Bar plot Example")  # Add a title to the plot
# plt.xlabel("Day")
# plt.ylabel("sales")
# plt.show()  # Finally, display the bar plot


#2.sns.countplot(): A count plot shows the number of occurrences of each category in a categorical variable
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# # Create a DataFrame with a categorical variable
# data = {"category": ["A", "B", "A", "C", "B", "A", "C", "B", "A"],
#         "count": [1, 2, 3, 4, 5, 6, 7, 8, 9]}
# df = pd.DataFrame(data)
# print(df)
# # Create a count plot using seaborn
# sns.countplot(x="category", data=df)  # Map 'category' to x-axis and count occurrences
# plt.title("count plot example")
# plt.xlabel("category")
# plt.ylabel("count")
# plt.show()  # Finally, display the count plot


#3.sns.boxplot(): A box plot shows the distribution of a numerical variable across different categories by displaying the median, quartiles, and outliers
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# # Create a DataFrame with a numerical variable and a categorical variable
# data = {"Gender": ["Male","Female","male"],
#         "Height": [5.5, 6.0, 5.8]}
# df = pd.DataFrame(data)
# print(df)
# # Create a box plot using seaborn
# sns.boxplot(x="Gender",y = "Height",data = df) 
# plt.title("Box plot Examole")
# plt.show()


#4.sns.violinplot(): A violin plot combines a box plot and a kernel density plot to show the distribution of a numerical variable across different categories
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# data = {"Gender":["male","female","male","female"],
#         "Height":[5.5, 6.0, 5.8, 5.7]}
# df = pd.DataFrame(data)
# print(df)
# # Create a violin plot using seaborn
# sns.violinplot(x = "Gender",y = "Height",data = df)
# plt.title("violin plot Example")
# plt.show()


#5.sns.stripplot(): A strip plot shows the distribution of a numerical variable across different categories by displaying individual data points
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# data = {"Gender":["male","female","male","female"],
#         "Height":[5.5, 6.0, 5.8, 5.7]}
# df = pd.DataFrame(data)
# print(df)
# # Create a violin plot using seaborn
# sns.stripplot(x = "Gender",y = "Height",data = df)
# plt.title("violin plot Example")
# plt.show()


#6.sns.swarmplot(): A swarm plot shows the distribution of a numerical variable across different categories by displaying individual data points in a way that avoids overlap
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# data =  {"product": ["A", "B", "C", "A", "B", "C"],
#         "price": [10, 20, 30, 15, 25, 35]}
# df = pd.DataFrame(data)
# print(df)
# # Create a swarm plot using seaborn
# sns.swarmplot(x="product", y="price", data=df)  # Map 'product' to x-axis and 'price' to y-axis
# plt.title("Swarm Plot Example")
# plt.xlabel("Product")  # Label for the x-axis
# plt.ylabel("Price")
# plt.show()  # Finally, display the swarm plot

#7.sns.catplot(): A categorical plot that can create bar plots, box plots, violin plots, etc., based on the kind argument
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

# # Create a DataFrame with a categorical variable and a numerical variable
# data = {"Category": ["A", "B", "C", "A", "B", "C"],
#         "Value": [10, 20, 30, 15, 25, 35]}
# df = pd.DataFrame(data)
# print(df)
# # Create a categorical plot using seaborn
# sns.catplot(x="Category", y="Value", kind="bar", data=df)
# plt.title("Categorical Plot Example")  # Add a title to the plot
# plt.xlabel("Category")  # Label for the x-axis
# plt.ylabel("Value")
# plt.show()  # Finally, display the categorical plot


#3.Distribution plots: used to visualize the distribution of a numerical variable
# #sns.histplot(): A histogram shows the distribution of a numerical variable by dividing the data into bins and counting the number of observations in each bin
# #sns.kdeplot(): A kernel density estimate (KDE) plot shows the probability density function of a numerical variable
# #sns.rugplot(): A rug plot shows the distribution of a numerical variable by displaying individual data points along the x-axis


# #1.sns.histplot(): A histogram shows the distribution of a numerical variable by dividing the data into bins and counting the number of observations in each bin
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# # Create a DataFrame with a numerical variable
# data = {"Age": [22, 25, 27, 30, 32, 35, 40, 45, 50, 55]}
# df = pd.DataFrame(data)
# print(df)
# # Create a histogram using seaborn
# sns.histplot(df['Age'], bins=5, kde=True)
# plt.title("Histogram Example")  # Add a title to the plot
# plt.xlabel("Age")  # Label for the x-axis
# plt.ylabel("Frequency")  # Label for the y-axis
# plt.grid(True)
# plt.show()  # Finally, display the histogram


#2.sns.kdeplot(): A kernel density estimate (KDE) plot shows the probability density function of a numerical variable
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# # Create a DataFrame with a numerical variable
# data = {"Age": [22, 25, 27, 30, 32, 35, 40, 45, 50, 55]}
# df = pd.DataFrame(data)
# print(df)
# # Create a kernel density estimate (KDE) plot using seaborn
# sns.kdeplot(df['Age'], shade=True, color='blue')  # Shade the area under the curve and set color to blue
# plt.title("KDE Plot Example")  # Add a title to the plot
# plt.xlabel("Age")  # Label for the x-axis
# plt.ylabel("Density")  # Label for the y-axis
# plt.grid(True)  # Display grid lines in the background
# plt.show()  # Finally, display the KDE plot

#4.Matric plots: used to visualize relationships between multiple numerical variables
# #sns.heatmap(): A heatmap shows the correlation between multiple numerical variables by displaying a color-coded matrix
# #sns.clustermap(): A clustermap shows the hierarchical clustering of multiple numerical variables by displaying a color-coded matrix with dendrograms
# #1.sns.heatmap(): A heatmap shows the correlation between multiple numerical variables by displaying a color-coded matrix
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# # Create a DataFrame with multiple numerical variables
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# data = {"Variable1": [1, 2, 3, 4, 5],
#         "Variable2": [5, 4, 3, 2, 1],
#         "Variable3": [2, 3, 4, 5, 6]}
# df = pd.DataFrame(data)
# print(df)
# # # Create a heatmap using seaborn
# sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
# plt.title("Heatmap Example")  # Add a title to the plot
# plt.xlabel("Variables")
# plt.ylabel("Variables")  # Label for the y-axis
# plt.show()  # Finally, display the heatmap


#sns.clustermap(): A clustermap shows the hierarchical clustering of multiple numerical variables by displaying a color-coded matrix with dendrograms
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# # # Create a DataFrame with multiple numerical variables
# data = {"Variable1": [1, 2, 3, 4, 5],
#         "Variable2": [5, 4, 3, 2, 1],
#         "Variable3": [2, 3, 4, 5, 6]}
# df = pd.DataFrame(data)
# print(df)
# # Create a clustermap using seaborn
# sns.clustermap(df.corr(), annot=True, cmap='coolwarm')  # Display the correlation matrix with clustering
# plt.title("Clustermap Example")  # Add a title to the plot
# plt.xlabel("Variables")  # Label for the x-axis
# plt.ylabel("Variables")  # Label for the y-axis
# plt.show()  # Finally, display the clustermap

#3.sns.pairplot(): A pair plot shows the relationships between multiple numerical variables by displaying scatter plots and histograms for each pair of variables
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# #load iris dataset
# df = sns.load_dataset("iris")  # Load the 'iris' dataset from seaborn's built-in datasets
# print(df.head(2))  # Display the first two rows of the dataset
# print(df.columns)  # Print the names of the columns in the dataset
# # Create a pair plot using seaborn
# sns.pairplot(df)  # Display scatter plots and histograms for each pair of variables
# plt.title("Pair Plot Example")
# plt.show()  # Finally, display the pair plot



#pairplot by hue by class
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# # Sample student reports
# data = {
# "Math": [78, 85, 92, 88, 76, 95, 89, 77],
# "Science": [82, 79, 88, 92, 80, 96, 85, 83],
# "English": [72, 75, 70, 78, 74, 80, 77, 73],
# "Class": ["A", "B", "A", "B", "A", "B", "A", "B"]
# }
# df = pd.DataFrame(data)
# # Pairplot with hue by Class
# sns.pairplot(df, hue="Class", diag_kind="hist")
# plt.suptitle("Pairplot of Student Marks by Class", y=1.02)
# plt.show()
