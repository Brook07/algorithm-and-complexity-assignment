import time
import copy
import pandas as pd
from sorting_algorithms import (
    bubble_sort, selection_sort, insertion_sort,
    merge_sort, quick_sort_wrapper, heap_sort
)

def read_words(filename, num_words):
    words = []
    with open(filename, 'r', encoding='utf-8') as f:
        for _ in range(num_words):
            line = f.readline()
            if not line:
                break
            words.append(line.strip())
    return words

def run_experiments():
    # Read the dataset
    all_words = read_words('words.txt', 1000)
    
    # Define dataset sizes
    sizes = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
    
    # Define algorithms
    algorithms = {
        'Bubble Sort': bubble_sort,
        'Selection Sort': selection_sort,
        'Insertion Sort': insertion_sort,
        'Merge Sort': merge_sort,
        'Quick Sort': quick_sort_wrapper,
        'Heap Sort': heap_sort
    }
    
    # Store results
    results = {algo_name: [] for algo_name in algorithms}
    results['Size'] = sizes
    
    print("Running experiments...")
    
    for size in sizes:
        print(f"Testing size: {size}")
        dataset = all_words[:size]
        
        for algo_name, algo_func in algorithms.items():
            # Create a deep copy to ensure each algorithm sorts the same unsorted data
            data_copy = copy.deepcopy(dataset)
            
            start_time = time.perf_counter()
            algo_func(data_copy)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            results[algo_name].append(execution_time)
            
    # Create a DataFrame to nicely display and save the results
    df = pd.DataFrame(results)
    
    # Reorder columns to put Size first
    cols = ['Size'] + list(algorithms.keys())
    df = df[cols]
    
    print("\nExperiment Results (Execution Time in Seconds):")
    print(df.to_string(index=False))
    
    # Save results to CSV for later use (e.g., plotting)
    df.to_csv('experiment_results.csv', index=False)
    print("\nResults saved to experiment_results.csv")

if __name__ == '__main__':
    run_experiments()
