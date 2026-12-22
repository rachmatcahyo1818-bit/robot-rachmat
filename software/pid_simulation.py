
from pid_controller import PIDController

import csv
import matplotlib.pyplot as plt


def simulate_pid():

    print("=" * 55)
    print("       ROBOT RACHMAT - PID SIMULATION")
    print("=" * 55)

    # PID configuration
    setpoint = 100.0

    kp = 0.8
    ki = 0.4
    kd = 0.05

    dt = 0.01
    simulation_time = 30.0

    # Increase integral limits for this simulation
    pid = PIDController(
        kp,
        ki,
        kd,
        output_limits=(-100, 100),
        integral_limits=(-500, 500)
    )

    time_data = []
    output_data = []
    setpoint_data = []
    error_data = []

    process_value = 0.0
    time = 0.0

    while time <= simulation_time:

        error = setpoint - process_value

        control = pid.compute(
            setpoint,
            process_value,
            dt
        )

        # First-order motor response model
        process_value += (
            (control - process_value) * dt * 2
        )

        time_data.append(time)
        output_data.append(process_value)
        setpoint_data.append(setpoint)
        error_data.append(setpoint - process_value)

        time += dt

    # Performance analysis
    overshoot = max(
        0,
        (max(output_data) - setpoint)
        / setpoint * 100
    )

    steady_state_error = abs(
        setpoint - output_data[-1]
    )

    rise_time = None

    for i, value in enumerate(output_data):
        if value >= setpoint * 0.9:
            rise_time = time_data[i]
            break

    settling_time = None

    for i in range(len(output_data)):
        if all(
            abs(value - setpoint) <= setpoint * 0.02
            for value in output_data[i:]
        ):
            settling_time = time_data[i]
            break

    # Display results
    print("\nSIMULATION RESULTS")
    print("-" * 55)

    print(f"Setpoint           : {setpoint:.2f}")
    print(f"Final Output       : {output_data[-1]:.2f}")
    print(f"Overshoot          : {overshoot:.2f} %")
    print(f"Steady State Error : {steady_state_error:.2f}")

    if rise_time is not None:
        print(f"Rise Time          : {rise_time:.3f} s")
    else:
        print("Rise Time          : Not reached")

    if settling_time is not None:
        print(f"Settling Time      : {settling_time:.3f} s")
    else:
        print("Settling Time      : Not reached")

    # Export simulation data
    with open(
        "pid_simulation_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Time",
            "Setpoint",
            "Output",
            "Error"
        ])

        writer.writerows(
            zip(
                time_data,
                setpoint_data,
                output_data,
                error_data
            )
        )

    print("\nCSV exported successfully!")

    # Generate PID response graph
    plt.figure(figsize=(11, 6))

    plt.plot(
        time_data,
        setpoint_data,
        "--",
        label="Setpoint"
    )

    plt.plot(
        time_data,
        output_data,
        label="PID Output"
    )

    plt.title("Robot Rachmat - PID Response")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Motor Speed")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig("pid_simulation_graph.png")

    print("Graph saved successfully!")

    plt.show()

    print("\nSIMULATION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    simulate_pid()
