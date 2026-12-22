
import csv
import matplotlib.pyplot as plt
from pathlib import Path
from statistics import mean

# ==========================================
# ROBOT RACHMAT - PID PERFORMANCE ANALYSIS
# ==========================================

CSV_FILE = Path("pid_simulation_results.csv")
GRAPH_FILE = Path("pid_performance_analysis.png")
REPORT_FILE = Path("pid_performance_report.txt")

if not CSV_FILE.exists():
    raise FileNotFoundError(f"CSV file not found: {CSV_FILE}")

# Read simulation data
time = []
setpoint = []
output = []
error = []

with CSV_FILE.open("r", newline="") as file:
    reader = csv.DictReader(file)

    required = {"Time", "Setpoint", "Output", "Error"}

    if not required.issubset(reader.fieldnames or []):
        raise ValueError("CSV columns are not valid.")

    for row in reader:
        time.append(float(row["Time"]))
        setpoint.append(float(row["Setpoint"]))
        output.append(float(row["Output"]))
        error.append(float(row["Error"]))

if len(time) < 2:
    raise ValueError("Not enough simulation data.")

target = setpoint[-1]
final_output = output[-1]
steady_output = mean(output[-max(1, len(output)//10):])

# Overshoot
overshoot = max(
    0.0,
    (max(output) - target) / abs(target) * 100
) if target != 0 else 0.0

# Steady-state error
steady_state_error = abs(target - steady_output)

# Rise time: 10% to 90%
low = 0.1 * target
high = 0.9 * target

t10 = next((t for t, y in zip(time, output)
            if y >= low), None)

t90 = next((t for t, y in zip(time, output)
            if y >= high), None)

rise_time = t90 - t10 if t10 is not None and t90 is not None else None

# Settling time: remains inside +/- 2% band
tolerance = abs(target) * 0.02
settling_time = None

for i in range(len(output)):
    if all(abs(y - target) <= tolerance for y in output[i:]):
        settling_time = time[i]
        break

# Performance evaluation
if steady_state_error <= abs(target) * 0.01 and overshoot <= 5:
    evaluation = "GOOD - PID response meets basic performance criteria."
elif steady_state_error <= abs(target) * 0.05:
    evaluation = "ACCEPTABLE - PID response needs further tuning."
else:
    evaluation = "NEEDS IMPROVEMENT - PID response requires tuning."

# Print results
results = [
    "ROBOT RACHMAT - PID PERFORMANCE ANALYSIS",
    "=" * 55,
    f"Total Samples        : {len(time)}",
    f"Simulation Duration : {time[-1]:.3f} seconds",
    f"Setpoint             : {target:.2f} RPM",
    f"Final Output         : {final_output:.2f} RPM",
    f"Average Final Output : {steady_output:.2f} RPM",
    f"Overshoot            : {overshoot:.2f} %",
    f"Steady State Error   : {steady_state_error:.3f} RPM",
    f"Rise Time            : {rise_time:.3f} s" if rise_time is not None else "Rise Time            : Not reached",
    f"Settling Time        : {settling_time:.3f} s" if settling_time is not None else "Settling Time        : Not reached",
    "",
    "PERFORMANCE EVALUATION",
    evaluation,
    "=" * 55
]

report = "\n".join(results)
print(report)

REPORT_FILE.write_text(report, encoding="utf-8")

# Plot performance
plt.figure(figsize=(11, 6))
plt.plot(time, setpoint, "--", label="Setpoint")
plt.plot(time, output, label="PID Output")
plt.axhline(target + tolerance, linestyle=":", label="Upper 2% limit")
plt.axhline(target - tolerance, linestyle=":", label="Lower 2% limit")

plt.title("Robot Rachmat - PID Performance Analysis")
plt.xlabel("Time (seconds)")
plt.ylabel("Motor Speed (RPM)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(GRAPH_FILE, dpi=300)
plt.show()

print("\nAnalysis completed successfully!")
print(f"Graph saved: {GRAPH_FILE}")
print(f"Report saved: {REPORT_FILE}")
