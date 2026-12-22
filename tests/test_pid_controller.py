
import unittest
from software.pid_controller import PIDController


class TestPIDController(unittest.TestCase):

    def test_pid_output(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(
            setpoint=100,
            measured_value=80,
            dt=0.1
        )

        self.assertAlmostEqual(result, 30.2)

    def test_zero_error(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(100, 100, 0.1)

        self.assertAlmostEqual(result, 0.0)

    def test_positive_error(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(100, 80, 0.1)

        self.assertGreater(result, 0)

    def test_negative_error(self):
        pid = PIDController(1.0, 0.1, 0.05)

        result = pid.compute(80, 100, 0.1)

        self.assertLess(result, 0)

    def test_integral_response(self):
        pid = PIDController(0.0, 1.0, 0.0)

        result = pid.compute(10, 0, 1.0)

        self.assertAlmostEqual(result, 10.0)


if __name__ == "__main__":
    unittest.main()
