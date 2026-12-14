import csv
import os

def log_query_metrics(filename, query_details):
    file_exists = os.path.isfile(filename)

    with open(filename, mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=query_details.keys())

        if not file_exists:
            writer.writeheader()  # Write header only once

        writer.writerow(query_details)


def log_summary_metrics(filename, summary_metrics):
    file_exists = os.path.isfile(filename)

    with open(filename, mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=summary_metrics.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(summary_metrics)
