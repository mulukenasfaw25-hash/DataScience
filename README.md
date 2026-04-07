Statistical Engine & Monte Carlo Simulation
Project Overview

This project provides a custom Python statistical engine (StatEngine) for analyzing 1D numerical datasets. It calculates central tendency (mean, median, mode), dispersion (variance, standard deviation), and outlier detection.

Additionally, it implements a Monte Carlo simulation to model daily server failures for a startup, demonstrating probabilistic behavior and the Law of Large Numbers.

Mathematical Logic
Central Tendency

Mean (xˉ): Average of all values.

xˉ=∑xi/n	​

Median: Middle value after sorting the data.
If odd length, median = middle element.
If even length, median = average of two middle elements.
Mode: Most frequent value(s).
Returns a list of all modes in multimodal datasets.
Returns "All values are unique" if no value repeats.
Dispersion
Variance measures how spread out the data is:

Population variance (σ2)
​
σ2=n∑(xi​−xˉ)2
	
Sample variance (s2) — Bessel’s correction:
s2=n−1∑(xi​−xˉ)2​	​

Standard Deviation: Square root of variance; average distance from the mean.
Outlier Detection
Outliers are values more than threshold standard deviations from the mean:
Outliers={xi| |xi-xˉ|>threshold.SD}
	​
Monte Carlo Simulation
Scenario: A server has a 4.5% chance of crashing each day.
The simulation runs for multiple durations (days) and counts daily crashes.
Simulated Probability:
Simulated Probability =  Total Crashes/Total Days

Interpretation:

With more days, the simulated probability approaches the theoretical 4.5% (Law of Large Numbers).
Using a small dataset to predict yearly maintenance is dangerous because random fluctuations can mislead budgeting.
Setup Instructions
Clone the repository
git clone https://github.com/<your-username>/statistical_engine.git
cd statistical_engine
Ensure Python 3.8+ is installed
Run the main program
python main.py
Run tests
python -m unittest discover -s tests
Usage Example
from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes

data = [100, 200, 200, 300, 400, 500]
engine = StatEngine(data)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Sample Variance:", engine.get_variance())
print("Outliers:", engine.get_outliers())

simulate_crashes(days=[10, 100, 10000])
Folder Structure
statistical_engine/
│
├── data/
│   └── sample_salaries.json
├── src/
│   ├── __init__.py
│   ├── stat_engine.py
│   └── monte_carlo.py
├── tests/
│   ├── __init__.py
│   └── test_stat_engine.py
├── README.md
└── main.py

Author

Muluken Asfaw

