"""
Program Name: Plotting Cubic Numbers
Name: Riddhi Agarwal
Purpose of program: Creates one subplot to show the cubes of numbers.
                The top graph shows the cube of first 5 values and bottom graph shows the cube of first 5000 values.
Starter code: None
Date: May 2, 2026
"""

import matplotlib.pyplot as plt

#Part 1 - First 5 Cubes:
ind_var1 = [1, 2, 3, 4, 5]
dep_var1 = [1, 8, 27, 64, 125]

#Part 2 - First 5000 Cubes:
ind_var2 = list(range(1,5001))
dep_var2 = [x**3 for x in ind_var2]

#Style
plt.style.use('dark_background')

#Creating subplots (Challenge)
figure, (ax_top, ax_bottom) = plt.subplots(2,1)

# Top graph
ax_top.plot(ind_var1, dep_var1, linewidth = 3, color = 'blue')
ax_top.set_title('First 5 Cubes', fontsize = 24, loc = 'center')
ax_top.set_xlabel('Value', fontsize = 14)
ax_top.set_ylabel('Cube of Value', fontsize = 14)

# Bottom graph
ax_bottom.plot(ind_var2, dep_var2, linewidth = 3, color = 'blue')
ax_bottom.set_title('First 5000 Cubes', fontsize = 24, loc = 'center')
ax_bottom.set_xlabel('Value', fontsize = 14)
ax_bottom.set_ylabel('Cube of Value', fontsize = 14)

#Spacing between 2 graphs
plt.tight_layout(pad = 3.0)

#Saving the plot as a file
plt.savefig("combined_cubes.png", bbox_inches = 'tight', pad_inches = 1.0)