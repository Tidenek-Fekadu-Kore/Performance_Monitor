import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import ScalarFormatter
from performance_monitor_mongoDB import calculate_cpu_energy_consumption, calculate_memory_energy_consumption

# Load the data from the CSV file
log_file_path_query = 'C:/Users/tfkore/Documents/project_files/parallel_execution/source/query_metrics.csv'
log_file_path_summary = 'C:/Users/tfkore/Documents/project_files/parallel_execution/source/summary_metrics.csv'
query_df = pd.read_csv(log_file_path_query)
summary_df = pd.read_csv(log_file_path_summary)

# Ensure 'Type' column exists and filter query data
if 'Type' in query_df.columns:
    query_data = query_df[query_df['Type'] == 'Query']
else:
    raise ValueError("'Type' column is missing in query data.")

# Ensure the columns exist in the dataframe before converting them
if 'Query_Start_Time' in query_df.columns:
    query_df['Query_Start_Time'] = pd.to_datetime(query_df['Query_Start_Time'])
else:
    raise ValueError("'Query_Start_Time' column is missing in query data.")

if 'Query_End_Time' in query_df.columns:
    query_df['Query_End_Time'] = pd.to_datetime(query_df['Query_End_Time'])
else:
    raise ValueError("'Query_End_Time' column is missing in query data.")

# Calculate Execution Time for each query
if 'Query_Start_Time' in query_df.columns and 'Query_End_Time' in query_df.columns:
    query_df['Execution_Time'] = (query_df['Query_End_Time'] - query_df['Query_Start_Time']).dt.total_seconds()

# Set up query numbers for the x-axis
query_numbers = np.arange(1, len(query_df) + 1)

# Convert 'CPU Usage' and 'Memory Usage' to numeric, forcing errors to NaN
query_df['CPU_Usage'] = pd.to_numeric(query_df['CPU_Usage'], errors='coerce')
query_df['Memory_Usage'] = pd.to_numeric(query_df['Memory_Usage'], errors='coerce')

# Calculate CPU and memory energy consumption if the columns exist
if 'CPU_Usage' in query_df.columns:
    query_df['Energy_Consumed_CPU'] = query_df.apply(
        lambda row: calculate_cpu_energy_consumption(row['CPU_Usage'], row['Execution_Time']), axis=1)
if 'Memory_Usage' in query_df.columns:
    query_df['Energy_Consumed_Memory'] = query_df.apply(
        lambda row: calculate_memory_energy_consumption(row['Memory_Usage'], row['Execution_Time']), axis=1)

# Calculate total and average values
total_execution_time = query_df['Execution_Time'].sum() if 'Execution_Time' in query_df.columns else 0
average_execution_time = query_df['Execution_Time'].mean() if 'Execution_Time' in query_df.columns else 0

total_cpu_energy_consumption = query_df['Energy_Consumed_CPU'].sum() if 'Energy_Consumed_CPU' in query_df.columns else 0
average_cpu_energy_consumption = query_df['Energy_Consumed_CPU'].mean() if 'Energy_Consumed_CPU' in query_df.columns else 0

total_memory_energy_consumption = query_df['Energy_Consumed_Memory'].sum() if 'Energy_Consumed_Memory' in query_df.columns else 0
average_memory_energy_consumption = query_df['Energy_Consumed_Memory'].mean() if 'Energy_Consumed_Memory' in query_df.columns else 0

# Function to plot bar graphs
def plot_bar_graph(x, y, title, xlabel, ylabel, avg_line=None, avg_label=None, file_name=None):
    plt.figure(figsize=(10, 6))
    plt.bar(query_numbers, y, color='b', label=ylabel)
    if avg_line is not None and avg_label is not None:
        plt.axhline(y=avg_line, color='orange', linestyle='--', label=avg_label)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(x)
    plt.legend()
    plt.grid(True)
    plt.gca().yaxis.set_major_formatter(ScalarFormatter(useOffset=False))
    plt.tight_layout()
    if file_name:
        plt.savefig(file_name, dpi=300)
    plt.show()

# Plot execution time vs. query number
if 'Execution_Time' in query_df.columns:
    plot_bar_graph(query_numbers, query_df['Execution_Time'],
                   'Execution Time vs. Query Number', 'Query Number', 'Execution Time (Seconds)',
                   average_execution_time, f'Average Execution Time: {average_execution_time:.2f} s',
                   'Execution_Time_vs_Query_Number.png')

# Plot CPU usage vs. query number
if 'CPU_Usage' in query_df.columns:
    plot_bar_graph(query_numbers, query_df['CPU_Usage'],
                   'CPU Usage vs. Query Number', 'Query Number', 'CPU Usage (%)',
                   file_name='CPU_Usage_vs_Query_Number.png')

# Plot memory usage vs. query number
if 'Memory_Usage' in query_df.columns:
    plot_bar_graph(query_numbers, query_df['Memory_Usage'],
                   'Memory Usage vs. Query Number', 'Query Number', 'Memory Usage (MB)',
                   file_name='Memory_Usage_vs_Query_Number.png')

# Plot CPU energy consumption vs. query number
if 'Energy_Consumed_CPU' in query_df.columns:
    plot_bar_graph(query_numbers, query_df['Energy_Consumed_CPU'],
                   'CPU Energy Consumption vs. Query Number', 'Query Number', 'CPU Energy Consumption (Joules)',
                   average_cpu_energy_consumption, f'Average CPU Energy: {average_cpu_energy_consumption:.2f} Joules',
                   'CPU_Energy_Consumption_vs_Query_Number.png')

# Plot memory energy consumption vs. query number
if 'Energy_Consumed_Memory' in query_df.columns:
    plot_bar_graph(query_numbers, query_df['Energy_Consumed_Memory'],
                   'Memory Energy Consumption vs. Query Number', 'Query Number', 'Memory Energy Consumption (Joules)',
                   average_memory_energy_consumption, f'Average Memory Energy: {average_memory_energy_consumption:.2f} Joules',
                   'Memory_Energy_Consumption_vs_Query_Number.png')

# Create a summary DataFrame for export
summary_data = {
    'Metric': [
        'Total Execution Time (Seconds)', 'Average Execution Time (Seconds)',
        'Total CPU Energy Consumption (Joules)', 'Average CPU Energy Consumption (Joules)',
        'Total Memory Energy Consumption (Joules)', 'Average Memory Energy Consumption (Joules)'
    ],
    'Value': [
        f"{total_execution_time:.2f}", f"{average_execution_time:.2f}",
        f"{total_cpu_energy_consumption:.2f}", f"{average_cpu_energy_consumption:.2f}",
        f"{total_memory_energy_consumption:.2f}", f"{average_memory_energy_consumption:.2f}"
    ]
}

# Create a DataFrame from the summary data
summary_df = pd.DataFrame(summary_data)

# Save the summary as a CSV file
summary_file_path = 'hardware_performance_summary.csv'
summary_df.to_csv(summary_file_path, index=False)

# Plot summary table as an image
fig, ax = plt.subplots(figsize=(10, 6))
ax.axis('tight')
ax.axis('off')
ax.table(cellText=summary_df.values, colLabels=summary_df.columns, cellLoc='center', loc='center')

# Save the summary table as an image
summary_table_image_path = 'performance_summary_table.png'
plt.savefig(summary_table_image_path, dpi=300)
plt.show()
