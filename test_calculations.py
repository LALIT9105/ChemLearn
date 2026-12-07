import unittest
from main import sensible_heat_duty


class TestSensibleHeatDuty(unittest.TestCase):
    def test_heating(self):
        self.assertAlmostEqual(sensible_heat_duty(2, 4.18, 20, 30), 83.6)

    def test_cooling(self):
        self.assertAlmostEqual(sensible_heat_duty(1, 4.18, 50, 40), -41.8)

    def test_negative_mass_flow_rejected(self):
        with self.assertRaises(ValueError):
            sensible_heat_duty(-1, 4.18, 20, 30)


if __name__ == "__main__":
    unittest.main()
