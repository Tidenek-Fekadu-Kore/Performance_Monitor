import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Load data
df = pd.read_csv('3D_relation_Table7.csv')

# Compute total energy and power
df['Total_Energy'] = df['Energy_Consumed_CPU']
df['Power_Consumption'] = df['Total_Energy'] / df['Execution_Time']

# Assign colors based on query type
unique_types = df['Type'].unique()
color_palette = ['blue', 'green', 'red', 'purple', 'orange', 'brown', 'pink', 'gray', 'olive', 'cyan']  # extend if needed
color_dict = {qtype: color for qtype, color in zip(unique_types, color_palette)}
colors = df['Type'].map(color_dict)

# Save updated DataFrame to CSV
df.to_csv('updated_query_data.csv', index=False)
print("Updated CSV saved as 'updated_query_data.csv'")

# 3D Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

scatter = ax.scatter(
    df['Input_Rows'], 
    df['Output_Rows'], 
    df['Power_Consumption'], 
    c=colors, 
    marker='o'
)

ax.set_xlabel('Total accessed rows')
ax.set_ylabel('Output Rows')
ax.set_zlabel('Power Consumption (W)')
#plt.title('Query Performance: Input vs Output vs Power Consumption')

# Add legend outside the plot to avoid overlap
for qtype in unique_types:
    ax.scatter([], [], [], color=color_dict[qtype], label=qtype)

ax.legend(
    title='Query type',
    loc='upper left',
    bbox_to_anchor=(1.05, 1),
    borderaxespad=0.,
    fontsize=7,  # Decrease legend font size
    title_fontsize=8  # Optional: slightly smaller title
)

# Save and show plot
plt.savefig('query_3d_plot.png', dpi=300, bbox_inches='tight')
plt.show()
