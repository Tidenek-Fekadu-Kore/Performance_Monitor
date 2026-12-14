import pandas as pd
import os


def log_query_metrics(file_path, query_details=None):
    # logging query-level metrics
    if query_details:
        query_details['Type'] = 'Query'
        df = pd.DataFrame([query_details])
        file_exists = os.path.exists(file_path) and os.stat(file_path).st_size > 0
        df.to_csv(file_path, mode='a', header=not file_exists, index=False)

def log_summary_metrics(file_path, summary_metrics=None):
    #logging summary metrics
    if summary_metrics:
        summary_df = pd.DataFrame(list(summary_metrics.items()), columns=['Metric', 'Value'])
        summary_df['Type'] = 'Summary'
        file_exists = os.path.exists(file_path) and os.stat(file_path).st_size > 0
        summary_df.to_csv(file_path, mode='a', header=not file_exists, index=False)
