import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import make_interp_spline

def plot_execution_times(df, multiplier=1, filename='graph.png', title='Execution Time vs Input Size'):
    plt.figure(figsize=(10, 6))
    
    sizes = df['Size'].values
    
    # Generate smooth x values for interpolation
    x_smooth = np.linspace(sizes.min(), sizes.max(), 300)
    
    # Plot each algorithm
    for column in df.columns:
        if column == 'Size':
            continue
            
        times = df[column].values * multiplier
        
        # Create spline for smooth curve
        try:
            spline = make_interp_spline(sizes, times, k=3)
            y_smooth = spline(x_smooth)
            # Ensure no negative times from interpolation
            y_smooth = np.maximum(y_smooth, 0)
            plt.plot(x_smooth, y_smooth, label=column, linewidth=2)
            # Scatter plot the actual points
            plt.scatter(sizes, times, alpha=0.5, s=20)
        except Exception as e:
            # Fallback to normal plot if interpolation fails
            plt.plot(sizes, times, label=column, marker='o', linewidth=2)

    plt.title(title, fontsize=14)
    plt.xlabel('Input Size (Number of Words)', fontsize=12)
    ylabel = 'Execution Time (Seconds)' if multiplier == 1 else f'Execution Time (Seconds x {multiplier})'
    plt.ylabel(ylabel, fontsize=12)
    plt.legend(loc='upper left', fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig(filename, dpi=300)
    print(f"Graph saved as {filename}")

def generate_graphs():
    try:
        df = pd.read_csv('experiment_results.csv')
    except FileNotFoundError:
        print("Error: experiment_results.csv not found. Run experiment.py first.")
        return

    # Plot normal graph
    plot_execution_times(
        df, 
        multiplier=1, 
        filename='execution_time_actual.png', 
        title='Sorting Algorithms: Execution Time vs Input Size'
    )
    
    # Plot x100 graph
    plot_execution_times(
        df, 
        multiplier=100, 
        filename='execution_time_x100.png', 
        title='Sorting Algorithms: Execution Time vs Input Size (Values x100)'
    )

if __name__ == '__main__':
    generate_graphs()
