import pandas as pd

# Load the CSV file
file_path = 'C:/Users/tfkore/Documents/project_files/parallel_execution/summary/summary_metrics.csv'
df = pd.read_csv(file_path)
# Display the first few rows of the DataFrame
print(df.head())

# Optional: Rename columns for better readability if needed
df.columns = ['Metric', 'R1_W1_D1', 'R1_W1_D2', 'R1_W1_D3', 'R1_W1_D4', 'R1_W1_D5']
import matplotlib.pyplot as plt
import seaborn as sns

# Set plot style
sns.set(style="whitegrid")

# Bar plot for Total Execution Time
plt.figure(figsize=(12, 6))
sns.barplot(x='Metric', y='value', hue='variable', data=pd.melt(df[df['Metric'] == 'Total Execution Time (s)'], id_vars=['Metric']))
plt.title('Total Execution Time for Different Workloads')
plt.xlabel('Workload')
plt.ylabel('Total Execution Time (s)')
plt.legend(title='Workload')
#plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('total_execution_time.png')
plt.show()

# Line plot for Average Execution Time
plt.figure(figsize=(12, 6))
#sns.lineplot(data=df[df['Metric'] == 'Average Execution Time (s)'].set_index('Metric').T)
sns.barplot(x='Metric', y='value', hue='variable', data=pd.melt(df[df['Metric'] == 'Average Execution Time (s)'], id_vars=['Metric']))
plt.title('Average Execution Time for Different Workloads')
plt.xlabel('Workload')
plt.ylabel('Average Execution Time (s)')
plt.legend(title='Workload')
plt.tight_layout()
plt.savefig('average_execution_time.png')
plt.show()

# Bar plot for Total and Average CPU and RAM Power Consumption
metrics = ['Total CPU Power Consumption (Joules)', 'Average CPU Power Consumption (Joules)', 'Total RAM Power Consumption (Joules)', 'Average RAM Power Consumption (Joules)']

plt.figure(figsize=(14, 8))
for metric in metrics:
    sns.barplot(x='Metric', y='value', hue='variable', data=pd.melt(df[df['Metric'] == metric], id_vars=['Metric']))
    plt.title(f'{metric}')
    plt.xlabel('Run')
    plt.ylabel(metric)
    plt.legend(title='Result by running queries 5 times')
    #plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f'{metric.lower().replace(" ", "_")}.png')
    plt.show()
# Export DataFrame to CSV
#df.to_csv('processed_hardware_performance_summary.csv', index=False)





