# The first charts. Seven daily sales numbers: printed, then
# drawn as a line with Matplotlib. Then the same chart with
# its parts: a title, names on the axes, a legend.
# This file needs no data files.

# The store head: did sales dip this week? On which day?
# The way we know: print the numbers and read them
days = [1, 2, 3, 4, 5, 6, 7]
sales = [120, 150, 135, 160, 90, 170, 180]
print(sales)

# The same numbers as a picture
import matplotlib.pyplot as plt   # the drawing library

plt.plot(days, sales)             # x values, then y values
plt.show()                        # draw the chart

# The parts of a chart: each line adds one part
plt.figure(figsize=(8, 5))            # the page: width, height
plt.plot(days, sales, label='Sales')  # the line, with a name
plt.title('Sales this week')          # the title
plt.xlabel('Day')                     # name of the x axis
plt.ylabel('Sales (thousand rupees)') # name of the y axis
plt.legend()                          # the box with the names
plt.show()

# What does label= add? It is the name of the line. On its
# own it draws nothing: plt.legend() shows the names in a box.
# With two lines, the box says which is which
target = [130, 130, 130, 130, 130, 130, 130]

plt.figure(figsize=(8, 5))
plt.plot(days, sales, label='Sales')     # name: Sales
plt.plot(days, target, label='Target')   # name: Target
plt.legend()                  # the box that shows the names
plt.show()
