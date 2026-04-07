# src/monte_carlo.py
import random

def simulate_crashes(days: list[int], crash_prob: float = 0.045):
    """
    Simulate server crashes over multiple durations and print results.
    """
    for day_count in days:
        crashes = sum(1 for _ in range(day_count) if random.random() < crash_prob)
        simulated_prob = crashes / day_count
        print(f"Days: {day_count}, Crashes: {crashes}, Simulated Probability: {simulated_prob:.4f}")