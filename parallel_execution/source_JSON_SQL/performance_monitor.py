from datetime import datetime
import shutil
import threading
import time
import logging
import os
from cpu_usage import get_cpu_usage
from ram_usage import get_memory_usage
#from log_metrics import log_query_metrics, log_summary_metrics 
from log_metrics import log_query_metrics
from database import connect_to_database, execute_queries, read_queries_from_file




def calculate_cpu_energy_consumption(cpu_usage, execution_time, TDP=45):
    TDP = 45  # Thermal Design Power in Watts for 13th Gen Intel(R) Core(TM) i7-13700H 
    """Calculate CPU energy consumption in Joules based on usage and execution time."""
    return TDP * (cpu_usage / 100.0) * execution_time

def calculate_memory_energy_consumption(memory_usage, execution_time):
    """Calculate Memory energy consumption in Joules based on usage in MB and execution time."""
    if memory_usage < 0 or execution_time < 0:
        raise ValueError("Memory usage and execution time must be positive values.")
    
    SPECIFIC_ENERGY_CONSUMPTION_RAM = 0.375  # W/GB
    memory_usage_gb = memory_usage / 1024.0  # Convert MB to GB
    return SPECIFIC_ENERGY_CONSUMPTION_RAM * memory_usage_gb * execution_time

def monitor_cpu_usage(cpu_usage_list, interval, stop_event):
    while not stop_event.is_set():
        cpu_usage = get_cpu_usage(interval=interval) # Measure CPU usage over the interval
        cpu_usage_list.append(cpu_usage)
        time.sleep(interval)# Wait for the specified interval before taking the next sample

def monitor_memory_usage(memory_usage_list, interval, stop_event):
    while not stop_event.is_set():
        memory_usage = get_memory_usage()
        memory_usage_list.append(memory_usage)# Measure memory usage
        time.sleep(interval)# Wait for the specified interval before taking the next sample


log_query_file = 'query_metrics.csv'
log_summary_file = 'summary_metrics.csv'

#def clear_log_files():
    # Remove log files if they exist
   # if os.path.exists(log_query_file):
    #    os.remove(log_query_file)

    #if os.path.exists(log_summary_file):
      #  os.remove(log_summary_file)


def clear_log_files():
    # Move the previous run's log into the "runs" folder instead of deleting it
    os.makedirs("runs", exist_ok=True)
    if os.path.exists(log_query_file):
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        shutil.move(log_query_file, os.path.join("runs", f"q_{stamp}.csv"))
    if os.path.exists(log_summary_file):
        os.remove(log_summary_file)
        
def main():
    # Clear the log files before starting a new run
    clear_log_files()
    
    # Database connection parameters
    db_name_relational = "CEBA-Relational" #dump_thesarde_montoldre
    #db_name_JSONB= "CEBA-DATA-2.5GB" #Export_master
    #db_name_tpch_benchmark= "tpch_benchmark" #Export_master_1gb
    #db_name_tpch_benchmark= "tpch_benchmark_3gb" #Export_master_3gb
    #db_name_tpch_benchmark= "tpch_benchmark_5gb" #Export_master_3gb
    user = "postgres"
    password = '0910915907Tf!'
    host = "localhost"  # Assuming localhost, change if needed
    port = '5432'
    
    # Connect to the database
    conn = connect_to_database(db_name_relational, user, password, host, port)
    if not conn:
        logging.error("Failed to connect to the database.")
        return

    # Read queries from workloads.sql
    query_file_path = 'path/parallel_execution/workload_for_PosgreSQL/workload_run_each_query'

    queries = read_queries_from_file(query_file_path)
    if not queries:
        logging.error("No queries found to execute.")
        return
     
    total_execution_time = 0
    total_energy_consumption_cpu = 0
    total_energy_consumption_memory = 0
    total_energy_consumption_memory_plus_cpu = 0
    
    # Create stop event to control monitoring threads
    stop_event = threading.Event()
    interval = 0.1

    # Start monitoring threads
    cpu_usage_samples = []
    memory_usage_samples = []
    cpu_thread = threading.Thread(target=monitor_cpu_usage, args=(cpu_usage_samples, interval, stop_event))
    memory_thread = threading.Thread(target=monitor_memory_usage, args=(memory_usage_samples, interval, stop_event))
    
    cpu_thread.start()
    memory_thread.start()

    try:
        logging.info("Starting performance monitoring and query execution.")
        
        for query in queries:
            # 1. Clear samples collected prior to this query
            #cpu_usage_samples.clear()
            #memory_usage_samples.clear()
            query_start_time = datetime.now()
            logging.info(f"Executing query: {query}")
            execute_queries(conn, [query])  # Execute one query at a time
            query_end_time = datetime.now()
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
         
            # Calculate execution time for the current query
            execution_time = (query_end_time - query_start_time).total_seconds()
            
            # Get average CPU and Memory usage during the execution of the query
            if cpu_usage_samples:
                average_cpu_usage = sum(cpu_usage_samples) / len(cpu_usage_samples)
            else:
                average_cpu_usage = 0

            if memory_usage_samples:
                average_memory_usage = sum(memory_usage_samples) / len(memory_usage_samples)
            else:
                average_memory_usage = 0

            # Calculate energy consumption using the provided formulas
            energy_consumed_cpu = calculate_cpu_energy_consumption(average_cpu_usage, execution_time)
            energy_consumed_memory = calculate_memory_energy_consumption(average_memory_usage, execution_time)
            total_energy_consumption_memory_plus_cpu = energy_consumed_memory + energy_consumed_cpu
            # Log the metrics for the executed query
            query_details = {
                'Query': query,
                'Timestamp': timestamp,
                'CPU_Usage':f"{average_cpu_usage:.2f}" ,
                'Memory_Usage':f"{average_memory_usage:.2f}",
                'Query_Start_Time':query_start_time,
                'Query_End_Time': query_end_time,
                'Execution_Time':f"{execution_time:.2f}",
                'Energy_Consumed_CPU':f"{energy_consumed_cpu:.2f}",
                'Energy_Consumed_Memory': f"{energy_consumed_memory:.2f}",
                'total_energy_consumption_memory_plus_cpu' : f"{ total_energy_consumption_memory_plus_cpu:.2f}",              
            }           
            log_query_metrics(log_query_file, query_details=query_details)
            logging.info(f"Logged metrics for query: {query}")
            
            total_execution_time += execution_time
            total_energy_consumption_memory += energy_consumed_memory
            total_energy_consumption_cpu += energy_consumed_cpu
            
        '''     
        # After all queries have been executed, calculate summary metrics
        average_execution_time = total_execution_time / len(queries) if queries else 0
        
        summary_metrics = {
            'Total_Execution_Time': f"{total_execution_time:.2f}",
            'Average_Execution_Time': f"{average_execution_time:.2f}",
            'Total_Energy_Consumption_CPU': f"{total_energy_consumption_cpu:.2f}",
            'Total_Energy_Consumption_Memory': f"{total_energy_consumption_memory:.2f}"
        }       
        log_summary_metrics(log_summary_file, summary_metrics=summary_metrics)
        '''
    except Exception as e:
        logging.error(f"An error occurred: {e}")
    finally:
        # Stop monitoring threads after all queries are executed
        stop_event.set()

        # Wait for threads to finish
        cpu_thread.join()
        memory_thread.join()

        # Close the database connection
        conn.close()
        logging.info("Connection closed.")
        logging.info("Monitoring stopped and all queries executed.")

if __name__ == "__main__":
    main()
