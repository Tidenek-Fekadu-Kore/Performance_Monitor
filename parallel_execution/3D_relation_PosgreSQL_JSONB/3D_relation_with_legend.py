import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.lines import Line2D
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import MaxNLocator

# =======================
# Load data
# =======================
df = pd.read_csv(
    'path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table7-8/3D_relation_Table7-8.csv'# Update with your file path
    'path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table9-10/3D_relation_Table9-10.csv'
    'path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table11-13/3D_relation_Table11-13.csv'

)

# =======================
#Compute total energy and power
# =======================
df = df[df['Execution_Time'] > 0]
df['Total_Energy'] = df['Energy_Consumed_CPU']
df['Power_Consumption'] = df['Total_Energy'] / df['Execution_Time']

# =======================
# Assign colors by query type
# =======================
unique_types = df['Type'].unique()
color_palette = [
    'blue', 'green', 'red', 'purple', 'orange',
    'brown', 'pink', 'gray', 'olive', 'cyan'
]
color_dict = dict(zip(unique_types, color_palette))
colors = df['Type'].map(color_dict)

# Save updated DataFrame to CSV
df.to_csv('path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table7-8/updated_query_data.csv', index=False)
#df.to_csv('path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table9-10/updated_query_data.csv', index=False)
#df.to_csv('path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table11-13/updated_query_data.csv', index=False)
print("Updated CSV saved as 'updated_query_data.csv'")

# =======================
# Legend elements (ACM-sized)
# =======================
legend_elements = [
    Line2D(
        [0], [0],
        marker='o',
        linestyle='None',
        label=qtype,
        markerfacecolor=color_dict[qtype],
        markeredgecolor='k',
        markeredgewidth=0.6,
        markersize=6
    )
    for qtype in unique_types
]

# =======================
# Create 3D plot (ACM-ready)
# =======================
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, projection='3d')

ax.set_box_aspect(None, zoom=0.85)

# =======================
# Scatter plot
# =======================
ax.scatter(
    df['Input_Rows'],
    df['Output_Rows'],
    df['Power_Consumption'],
    c=colors,
    marker='o',
    s=30,
    edgecolor='k',
    linewidth=0.3,
    depthshade=False
)

# =======================
# Axis labels
# =======================
ax.set_xlabel(
    'Total Accessed Rows',
    labelpad=8,
    fontsize=9,
    fontweight='normal'
)

ax.set_ylabel(
    'Output Rows',
    labelpad=8,
    fontsize=9,
    fontweight='normal'
)

ax.set_zlabel(
    'Power Consumption (W)',
    labelpad=12,
    fontsize=9,
    fontweight='normal'
)


# =======================
# Tick styling and density (Consistent across all axes)
# =======================
ax.tick_params(axis='x', which='major', labelsize=8)
ax.tick_params(axis='y', which='major', labelsize=8)
ax.tick_params(axis='z', which='major', labelsize=8)

ax.xaxis.set_major_locator(MaxNLocator(nbins=4))
ax.yaxis.set_major_locator(MaxNLocator(nbins=4))
ax.zaxis.set_major_locator(MaxNLocator(nbins=4))

# Scientific notation font size
ax.xaxis.get_offset_text().set_fontsize(8)
ax.yaxis.get_offset_text().set_fontsize(8)
ax.zaxis.get_offset_text().set_fontsize(8)

# =======================
# Viewing angle
# =======================
ax.view_init(elev=25, azim=-60)

# =======================
# Legend
# =======================
ax.legend(
    handles=legend_elements,
    title='Query type',
    loc='upper center',
    bbox_to_anchor=(0.5, 1.25),
    ncol=2,
    fontsize=8,
    title_fontsize=9,
    frameon=False,
    columnspacing=0.8,
    handletextpad=0.3
)

# =======================
# Save figure (SAME DIRECTORY)
# =======================
plot_path_png = (
    'path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table7-8/query_3d_plot_acm.png'# Update with your desired file path
    #'path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table9-10/query_3d_plot_acm.png'
    #'path/parallel_execution/3D_relation_PosgreSQL_JSONB/3D_relation_Table11-13/query_3d_plot_acm.png'
)

plot_path_pdf = plot_path_png.replace('.png', '.pdf')

plt.savefig(
    plot_path_png,
    dpi=600,
    bbox_inches='tight',
    pad_inches=0.4
)

plt.savefig(
    plot_path_pdf,
    bbox_inches='tight',
    pad_inches=0.4
)

plt.show()
