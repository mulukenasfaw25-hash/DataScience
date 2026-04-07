# main.py
from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes

# Sample dataset
sample_data = [100, 200, 200, 300, 400, 500, 1000, 2000, 150, 200, 250, 300, 350]

# Part 1: StatEngine
print("=== StatEngine Analysis ===")
engine = StatEngine(sample_data)
print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Sample Variance:", engine.get_variance())
print("Population Variance:", engine.get_variance(is_sample=False))
print("Sample Standard Deviation:", engine.get_standard_deviation())
print("Population Standard Deviation:", engine.get_standard_deviation(is_sample=False))
print("Outliers (threshold=2):", engine.get_outliers())

# Part 2: Monte Carlo Simulation
print("\n=== Monte Carlo Server Crash Simulation ===")
simulate_crashes(days=[10, 100, 10000])