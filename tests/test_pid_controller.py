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


if __name__ == "__main__":
    unittest.main()