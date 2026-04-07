# tests/test_stat_engine.py
import unittest
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):
    def test_mean(self):
        engine = StatEngine([1, 2, 3, 4, 5])
        self.assertEqual(engine.get_mean(), 3)
    
    def test_median_odd(self):
        engine = StatEngine([1, 3, 2])
        self.assertEqual(engine.get_median(), 2)
    
    def test_median_even(self):
        engine = StatEngine([1, 2, 3, 4])
        self.assertEqual(engine.get_median(), 2.5)
    
    def test_mode_single(self):
        engine = StatEngine([1, 2, 2, 3, 4])
        self.assertEqual(engine.get_mode(), [2])
    
    def test_mode_unique(self):
        engine = StatEngine([1, 2, 3, 4])
        self.assertEqual(engine.get_mode(), "All values are unique")
    
    def test_variance_sample(self):
        engine = StatEngine([1, 2, 3, 4])
        self.assertAlmostEqual(engine.get_variance(), 1.6666666666666667)
    
    def test_variance_population(self):
        engine = StatEngine([1, 2, 3, 4])
        self.assertAlmostEqual(engine.get_variance(is_sample=False), 1.25)
    
    def test_outliers(self):
        engine = StatEngine([1, 2, 3, 100])
        outliers = engine.get_outliers(threshold=2)
        self.assertEqual(outliers, [100])
    
    def test_empty_data(self):
        with self.assertRaises(ValueError):
            StatEngine([])
    
    def test_mixed_data(self):
        engine = StatEngine([1, "a", 2, None, 3])
        self.assertEqual(engine.data, [1, 2, 3])

if __name__ == "__main__":
    unittest.main()