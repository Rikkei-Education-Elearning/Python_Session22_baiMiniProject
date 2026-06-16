import unittest

from energy_monitor import (
    calculate_energy_financials
)


class TestEnergyFinancials(unittest.TestCase):

    def test_no_discount(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 10000,
                "status": "Normal"
            }
        ]

        result = calculate_energy_financials(
            devices
        )

        self.assertEqual(
            result,
            (
                10000,
                0,
                30000000
            )
        )

    def test_exact_discount_boundary(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 50000,
                "status": "Normal"
            }
        ]

        result = calculate_energy_financials(
            devices
        )

        self.assertEqual(
            result,
            (
                50000,
                3,
                145500000
            )
        )

    def test_above_discount_boundary(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 60000,
                "status": "Normal"
            }
        ]

        result = calculate_energy_financials(
            devices
        )

        self.assertEqual(
            result,
            (
                60000,
                3,
                174600000
            )
        )


if __name__ == "__main__":
    unittest.main()