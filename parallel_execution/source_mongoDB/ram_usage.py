import psutil

def get_memory_usage():
    """Returns the current system-wide memory usage in MB."""
    memory_usage = psutil.virtual_memory()
    # Convert bytes to MB
    memory_usage_mb = memory_usage.used / (1024 * 1024)  
    return memory_usage_mb

