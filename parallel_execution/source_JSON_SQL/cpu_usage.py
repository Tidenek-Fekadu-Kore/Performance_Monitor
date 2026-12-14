import psutil

def get_cpu_usage(interval=0.1):
    """
    Get the current CPU usage percentage.
    """
    return psutil.cpu_percent(interval=interval)
