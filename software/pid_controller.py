class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral = 0.0
        self.previous_error = 0.0

    def compute(self, setpoint, measured_value, dt):
        error = setpoint - measured_value

        self.integral += error * dt

        derivative = (
            (error - self.previous_error) / dt
            if dt > 0 else 0.0
        )

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output


if __name__ == "__main__":
    pid = PIDController(1.0, 0.1, 0.05)

    result = pid.compute(
        setpoint=100,
        measured_value=80,
        dt=0.1
    )

    print(f"PID Output: {result:.2f}")