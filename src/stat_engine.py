# src/stat_engine.py
from typing import List, Union
from collections import Counter
import math

Number = Union[int, float]

class StatEngine:
    def __init__(self, data: List[Number]):
        # Clean data: keep only int/float
        self.data = [x for x in data if isinstance(x, (int, float))]
        if not self.data:
            raise ValueError("Data must contain at least one numerical value.")
    
    def get_mean(self) -> float:
        return sum(self.data) / len(self.data)
    
    def get_median(self) -> float:
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 1:
            return sorted_data[mid]
        else:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    
    def get_mode(self) -> Union[str, List[Number]]:
        count = Counter(self.data)
        max_freq = max(count.values())
        modes = [k for k, v in count.items() if v == max_freq]
        if len(modes) == len(count):
            return "All values are unique"
        return modes
    
    def get_variance(self, is_sample: bool = True) -> float:
        n = len(self.data)
        mean = self.get_mean()
        sum_squared_diff = sum((x - mean) ** 2 for x in self.data)
        if is_sample:
            if n < 2:
                raise ValueError("Sample variance requires at least two data points.")
            return sum_squared_diff / (n - 1)
        else:
            return sum_squared_diff / n
    
    def get_standard_deviation(self, is_sample: bool = True) -> float:
        return math.sqrt(self.get_variance(is_sample))
    
    def get_outliers(self, threshold: float = 2) -> List[Number]:
        mean = self.get_mean()
        std_dev = self.get_standard_deviation()
        return [x for x in self.data if abs(x - mean) > threshold * std_dev]