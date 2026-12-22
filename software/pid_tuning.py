
from pid_controller import PIDController
import csv
import matplotlib.pyplot as plt


def simulate(kp, ki, kd):
    setpoint = 100.0
    dt = 0.01
    duration = 30.0

    pid = PIDController(
        kp, ki, kd,
        output_limits=(0, 100),
        integral_limits=(-500, 500)
    )

    time_data = []
    output_data = []

    process_value = 0.0
    t = 0.0

    while t <= duration:
        control = pid.compute(
            setpoint, process_value, dt
        )

        process_value += (
            (control - process_value) * dt * 2
        )

        time_data.append(t)
        output_data.append(process_value)
        t += dt

    overshoot = max(
        0,
        (max(output_data) - setpoint)
        / setpoint * 100
    )

    error = abs(setpoint - output_data[-1])

    t10 = next(
        (time_data[i] for i, v in enumerate(output_data)
         if v >= 10), None
    )

    t90 = next(
        (time_data[i] for i, v in enumerate(output_data)
         if v >= 90), None
    )

    rise_time = (
        t90 - t10
        if t10 is not None and t90 is not None
        else None
    )

    outside = [
        i for i, v in enumerate(output_data)
        if abs(v - setpoint) > setpoint * 0.02
    ]

    settling_time = (
        time_data[outside[-1] + 1]
        if outside and outside[-1] + 1 < len(time_data)
        else (None if outside else 0.0)
    )

    return {
        "Kp": kp,
        "Ki": ki,
        "Kd": kd,
        "Overshoot": overshoot,
        "Steady_Error": error,
        "Rise_Time": rise_time,
        "Settling_Time": settling_time,
        "time": time_data,
        "output": output_data
    }


def main():
    print("=" * 60)
    print("ROBOT RACHMAT - PID AUTO TUNING")
    print("=" * 60)

    kp_values = [0.4, 0.6, 0.8, 1.0, 1.2, 1.5]
    ki_values = [0.1, 0.2, 0.4, 0.6, 0.8]
    kd_values = [0.0, 0.02, 0.05, 0.1]

    results = []

    total = (
        len(kp_values)
        * len(ki_values)
        * len(kd_values)
    )

    count = 0

    for kp in kp_values:
        for ki in ki_values:
            for kd in kd_values:

                result = simulate(kp, ki, kd)
                count += 1

                rise = result["Rise_Time"]
                settling = result["Settling_Time"]

                if settling is None or rise is None:
                    score = float("inf")
                else:
                    score = (
                        settling
                        + 0.25 * rise
                        + 2 * result["Overshoot"]
                        + result["Steady_Error"]
                    )

                result["Score"] = score
                results.append(result)

                print(
                    f"Testing {count}/{total}: "
                    f"Kp={kp}, Ki={ki}, Kd={kd}"
                )

    results.sort(key=lambda x: x["Score"])

    valid = [
        r for r in results
        if r["Score"] != float("inf")
    ]

    print("\nTOP 10 PID CONFIGURATIONS")
    print("-" * 85)

    for i, r in enumerate(valid[:10], 1):
        print(
            f"{i}. Kp={r['Kp']:.2f} "
            f"Ki={r['Ki']:.2f} "
            f"Kd={r['Kd']:.2f} | "
            f"Overshoot={r['Overshoot']:.2f}% | "
            f"Rise={r['Rise_Time']:.3f}s | "
            f"Settling={r['Settling_Time']:.3f}s | "
            f"Error={r['Steady_Error']:.4f}"
        )

    if not valid:
        print("No valid PID configuration found.")
        return

    best = valid[0]

    print("\nBEST PID CONFIGURATION")
    print("-" * 50)
    print(f"Kp             : {best['Kp']}")
    print(f"Ki             : {best['Ki']}")
    print(f"Kd             : {best['Kd']}")
    print(f"Overshoot      : {best['Overshoot']:.3f}%")
    print(f"Rise Time      : {best['Rise_Time']:.3f} s")
    print(f"Settling Time  : {best['Settling_Time']:.3f} s")
    print(f"Steady Error   : {best['Steady_Error']:.4f}")

    with open(
        "pid_tuning_results.csv",
        "w",
        newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Kp", "Ki", "Kd",
                "Overshoot", "Steady_Error",
                "Rise_Time", "Settling_Time", "Score"
            ]
        )
        writer.writeheader()

        for r in results:
            writer.writerow({
                k: r[k] for k in writer.fieldnames
            })

    plt.figure(figsize=(11, 6))

    plt.plot(
        best["time"],
        [100] * len(best["time"]),
        "--",
        label="Setpoint"
    )

    plt.plot(
        best["time"],
        best["output"],
        label="Optimized PID"
    )

    plt.title("Robot Rachmat - Optimized PID Response")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Motor Speed (RPM)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig("pid_tuning_graph.png")
    plt.show()

    print("\nCSV and graph saved successfully!")
    print("PID AUTO TUNING COMPLETED")


if __name__ == "__main__":
    main()
