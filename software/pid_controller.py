
class PIDController:
    def __init__(
        self,
        kp,
        ki,
        kd,
        output_limits=(-100.0, 100.0),
        integral_limits=(-100.0, 100.0)
    ):
        self.kp = float(kp)
        self.ki = float(ki)
        self.kd = float(kd)

        self.min_output, self.max_output = output_limits
        self.min_integral, self.max_integral = integral_limits

        if self.min_output > self.max_output:
            raise ValueError("Invalid output limits")

        if self.min_integral > self.max_integral:
            raise ValueError("Invalid integral limits")

        self.integral = 0.0
        self.previous_error = 0.0
        self.previous_measurement = None

    def reset(self):
        self.integral = 0.0
        self.previous_error = 0.0
        self.previous_measurement = None

    def compute(self, setpoint, measured_value, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")

        error = setpoint - measured_value

        # Proportional
        proportional = self.kp * error

        # Derivative on measurement to reduce derivative kick
        if self.previous_measurement is None:
            derivative = 0.0
        else:
            derivative = (
                -(measured_value - self.previous_measurement) / dt
            )

        derivative_term = self.kd * derivative

        # Integral with anti-windup
        candidate_integral = self.integral + error * dt

        candidate_integral = max(
            self.min_integral,
            min(self.max_integral, candidate_integral)
        )

        candidate_output = (
            proportional
            + self.ki * candidate_integral
            + derivative_term
        )

        # Conditional integration
        if (
            self.min_output <= candidate_output <= self.max_output
            or (candidate_output > self.max_output and error < 0)
            or (candidate_output < self.min_output and error > 0)
        ):
            self.integral = candidate_integral

        # Final PID output
        output = (
            proportional
            + self.ki * self.integral
            + derivative_term
        )

        output = max(
            self.min_output,
            min(self.max_output, output)
        )

        self.previous_error = error
        self.previous_measurement = measured_value

        return output
