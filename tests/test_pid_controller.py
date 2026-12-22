
import unittest

from software.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_pid_output(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(100, 80, 0.1)

        self.assertAlmostEqual(result, 20.2)

    def test_positive_error(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(100, 80, 0.1)

        self.assertGreater(result, 0)

    def test_negative_error(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(80, 100, 0.1)

        self.assertLess(result, 0)

    def test_zero_error(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(100, 100, 0.1)

        self.assertEqual(result, 0)

    def test_integral_response(self):
        pid = PIDController(0, 1.0, 0)

        pid.compute(10, 0, 1)

        self.assertEqual(pid.integral, 10)

    def test_derivative_response(self):
        pid = PIDController(0, 0, 1)

        pid.compute(100, 10, 0.1)
        result = pid.compute(100, 20, 0.1)

        self.assertAlmostEqual(result, -100)

    def test_output_limit(self):
        pid = PIDController(
            10, 10, 0,
            output_limits=(-100, 100)
        )

        result = pid.compute(100, 0, 1)

        self.assertEqual(result, 100)

    def test_anti_windup(self):
        pid = PIDController(
            10, 1, 0,
            output_limits=(-100, 100),
            integral_limits=(-1000, 1000)
        )

        for _ in range(100):
            pid.compute(100, 0, 1)

        self.assertEqual(pid.integral, 0)

    def test_reset(self):
        pid = PIDController(1, 1, 1)

        pid.compute(100, 50, 0.1)
        pid.reset()

        self.assertEqual(pid.integral, 0)
        self.assertEqual(pid.previous_error, 0)
        self.assertIsNone(pid.previous_measurement)

    def test_invalid_dt(self):
        pid = PIDController(1, 0.1, 0.05)

        with self.assertRaises(ValueError):
            pid.compute(100, 80, 0)

    def test_integral_limits(self):
        pid = PIDController(
            0, 1, 0,
            integral_limits=(-10, 10)
        )

        for _ in range(100):
            pid.compute(100, 0, 1)

        self.assertEqual(pid.integral, 10)


if __name__ == "__main__":
    unittest.main()
