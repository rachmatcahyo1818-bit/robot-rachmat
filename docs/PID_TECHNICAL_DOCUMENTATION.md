\# PID CONTROLLER – TECHNICAL DOCUMENTATION



\## 1. Introduction



This document describes the software architecture, mathematical principles, control algorithm, and performance evaluation of the PID controller developed for Robot Rachmat.



The controller is designed for DC motor speed regulation using feedback control.



\## 2. Control System Architecture



The PID control system consists of:



1\. Setpoint – Desired motor speed.

2\. Feedback – Actual motor speed measurement.

3\. Error Calculation – Difference between desired and measured speed.

4\. PID Controller – Calculates the control output.

5\. Motor Driver – Receives the control signal.

6\. DC Motor – Produces mechanical rotation.

7\. Encoder – Measures motor rotation and provides feedback.



The control process operates continuously to minimize speed error.



\## 3. PID Mathematical Model



The controller uses three control components:



\- Proportional: responds to current error.

\- Integral: corrects accumulated error.

\- Derivative: responds to measurement changes.



The general equation is:



u(t) = Kp e(t) + Ki ∫e(t)dt + Kd de(t)/dt



Where:



\- u(t): Controller output.

\- e(t): Speed error.

\- Kp: Proportional gain.

\- Ki: Integral gain.

\- Kd: Derivative gain.



\## 4. Anti-Windup Implementation



Integral windup occurs when the integral term continues accumulating while the controller output is saturated.



The implementation uses conditional integration.



The integral is updated only when:

\- The calculated output is within output limits.

\- The output is above its maximum and the error requests a reduction.

\- The output is below its minimum and the error requests an increase.



This prevents excessive integral accumulation and improves recovery from saturation.



\## 5. Derivative on Measurement



The derivative term is calculated using the change in measured value:



D = -Kd × (measurement change / dt)



This approach helps reduce derivative kick when the setpoint changes suddenly.



\## 6. Output Saturation



The controller applies minimum and maximum output limits.



This prevents the calculated control signal from exceeding the configured operating range.



The default output limits are -100 to +100.



\## 7. Software Architecture



The software contains three primary modules:



\### pid\_controller.py



Implements the PID algorithm, integral protection, derivative calculation, output limitation, and reset function.



\### pid\_simulation.py



Simulates the motor response and records PID output over time.



\### pid\_analysis.py



Processes simulation data, calculates performance indicators, and generates graphical analysis.



\## 8. Performance Evaluation



Simulation reference:



\- Setpoint: 100 RPM.

\- Duration: approximately 30 seconds.

\- Sampling interval: 0.01 seconds.

\- Total samples: 3,000.



Results:



| Parameter | Result |

|---|---:|

| Final Output | 99.96 RPM |

| Average Output | 99.94 RPM |

| Overshoot | 0.00% |

| Steady-State Error | 0.062 RPM |

| Rise Time | 7.150 seconds |

| Settling Time | 13.940 seconds |



The results demonstrate good tracking performance in the simulation model.



\## 9. Software Validation



The controller passed 11 automated unit tests.



Validation includes output calculation, integral response, anti-windup, derivative response, output limits, invalid time intervals, and reset behavior.



\## 10. Limitations



The current results are based on software simulation.



Actual motor characteristics, encoder feedback, electrical noise, mechanical load, and driver limitations have not yet been validated in physical hardware.



Therefore, simulation performance should not be treated as measured physical motor performance.



\## 11. Future Work



\- Physical DC motor integration.

\- Encoder feedback implementation.

\- Real-time speed measurement.

\- PID parameter tuning using actual motor data.

\- Load disturbance testing.

\- Integration with robot motion control.



\## 12. Conclusion



The software PID controller has successfully completed its initial development, simulation, performance analysis, and automated testing stages.



The next step is physical implementation and experimental validation.



\## Anti-Windup Protection



The PID controller uses integral anti-windup protection

to prevent excessive integral accumulation when the

controller output reaches its saturation limits.



This improves controller stability and helps the

system recover when the output returns to its

normal operating range.

