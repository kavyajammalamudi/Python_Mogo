#Matplotlib is a pyhton library used for data visualization.
# It is widely used for creating static, animated, and interactive visualizations in Python.
# It can be used to create a wide variety of plots, including line plots, scatter plots, bar charts, histograms, and more.
# It is often used in conjunction with NumPy and Pandas for data analysis and manipulation.

# import matplotlib.pyplot as plt
# import numpy as np
# x = np.arange(11)
# y = np.arange(11)
# plt.plot(x,y)#create line plot
# plt.xlabel("x-axis")#add labels and title
# plt.ylabel("y-axis")
# plt.title("simple plot")
# plt.show()  #display the plot




# #this the basic ploting
# import matplotlib.pyplot as plt
# x = [1, 2, 3, 4, 5]
# y = [2, 3, 5, 7, 11]
# plt.plot(x, y)  # create a line plot
# plt.show()  # display the plot

# #Common Plot Types:

# # plt.plot() → Line plot

# # plt.scatter() → Scatter plot

# # plt.bar() / plt.barh() → Bar plots

# # plt.hist() → Histogram (distribution of data)

# # plt.pie() → Pie chart
# # plt.boxplot() → Box plot (distribution summary)
# # plt.imshow() → Display image data
# # plt.contour() → Contour plot (3D surface)
# # plt.errorbar() → Error bar plot (with error margins)

# # plt.fill() → Filled area plot
# # plt.stem() → Stem plot (discrete data)
# # plt.hexbin() → Hexagonal binning plot (2D histogram)

# #labels and titles
# # plt.plot(x,y)
# # plt.xlabel("x-axis") # add x-axis label
# # plt.ylabel("y-axis") # add y-axis label
# # plt.title("Simple Line Plot") # add title
# # plt.show()  # display the plot

# # #stypling and customization
# # plt.plot(x,y)
# # plt.title("line graph")
# # plt.xlabel("x-axis")
# # plt.ylabel("y-axis")
# # plt.show() # display the plot
# # plt.grid(True) # add grid lines that is useful for better readability
# # plt.legend(["line 1"]) # add legend to the plot used for identifying multiple lines
# # plt.savefig("line_plot.png") # save the plot as an image file
# # #plt.savefig() can save the plot in various formats like PNG, PDF, SVG, etc.


# #working with images
# import matplotlib.pyplot as plt
# import numpy as np
# #create dummmy image
# image = np.random.rand(100,100) # create a random 100x100 image
# plt.imshow(image,cmap = "gray")  # display the image in grayscale
# plt.colorbar() # add a colorbar to indicate intensity values
# plt.title("image plot")
# plt.show()  # show the image plot


#working with histograms (histogram is a graphical representation of the distribution of numerical data)
# import matplotlib.pyplot as plt
# import numpy as np
# data = np.random.randn(1000)
# plt.hist(data, bins=30, color="purple", alpha=0.7) #here this line creates a histogram of the data and sets the number of bins to 30, color to purple, and transparency to 0.7
# # bins=30 → divides into 30 smaller parts, making the histogram more detailed.

# # # bins='auto' → Matplotlib automatically decides the best bin size.
# plt.title("Data Distribution")
# plt.show()

# #working with scatter plots (scatter plot is used for visualizing the relationship between two numerical variables)
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.random.rand(100)  # generate 100 random x values
# y = np.random.rand(100)  # generate 100 random y values
# plt.scatter(x, y, color='blue', alpha=0.5)  # create a scatter plot with blue points and 50% transparency
# plt.title("Scatter Plot Example")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.grid(True)
# plt.show()  # display the scatter plot

# #working with bar charts (bar chart is used to represent categorical data with rectangular bars)
# import matplotlib.pyplot as plt
# import numpy as np
# categories = ['A', 'B', 'C', 'D', 'E']
# values = [5, 7, 3, 8, 6]
# plt.bar(categories, values, color='orange')  # create a bar chart with orange bars
# plt.title("Bar Chart Example")
# plt.xlabel("Categories")
# plt.ylabel("Values")
# plt.grid(axis='y')
# plt.show()  # display the bar chart

# #working with pie charts (pie chart is used to represent proportions of a whole)
import matplotlib.pyplot as plt
labels = ['Python', 'Java', 'C++', 'JavaScript']
sizes = [30, 25, 20, 25]  # sizes of each slice
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen']  # colors for each slice
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)  # create a pie chart with percentages
plt.axis('equal')
plt.title("Pie Chart Example")
plt.show()  # display the pie chart

# #working with box plots (box plot is used to visualize the distribution of data based on a five-number summary)
# import matplotlib.pyplot as plt
# import numpy as np
# data = np.random.randn(100)  # generate 100 random data points
# plt.boxplot(data, vert=True, patch_artist=True, boxprops=dict(facecolor='lightblue', color='blue'), medianprops=dict(color='red'))  # create a box plot with custom colors
# plt.title("Box Plot Example")
# plt.ylabel("Values")
# plt.grid(axis='y')
# plt.show()  # display the box plot

# #working with outliers (outliers are data points that differ significantly from other observations)
# import matplotlib.pyplot as plt
# import numpy as np
# data = np.random.randn(100)  # generate 100 random data points
# outliers = np.random.choice(data, size=5, replace=False)
# data_with_outliers = np.concatenate((data, outliers))  # add outliers to the data
# plt.boxplot(data_with_outliers, vert=True, patch_artist=True, boxprops=dict(facecolor='lightgreen', color='green'), medianprops=dict(color='red'))
# plt.title("Box Plot with Outliers")
# plt.ylabel("Values")
# plt.grid(axis='y')
# plt.show()  # display the box plot with outliers

# #working with subplots (subplots are used to create multiple plots in a single figure)
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.linspace(0, 10, 100)
# y1 = np.sin(x)
# y2 = np.cos(x)
# y3 = np.tan(x)
# fig, axs = plt.subplots(3, 1, figsize=(8, 10))  # create a figure with 3 subplots in a single column
# axs[0].plot(x, y1, color='blue')
# axs[0].set_title('Sine Wave')
# axs[0].set_ylabel('Amplitude')
# axs[0].grid(True)
# axs[1].plot(x, y2, color='orange')
# axs[1].set_title('Cosine Wave')
# axs[1].set_ylabel('Amplitude')
# axs[1].grid(True)
# axs[2].plot(x, y3, color='green')
# axs[2].set_title('Tangent Wave')
# axs[2].set_ylabel('Amplitude')
# axs[2].set_xlabel('Time')
# axs[2].grid(True)
# plt.tight_layout()
# plt.show()  # display the subplots

