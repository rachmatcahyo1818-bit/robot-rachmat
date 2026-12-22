\# ROBOT RACHMAT

\## DC Motor PID Speed Control \& Performance Analysis



\*\*Project:\*\* Robot Rachmat  

\*\*Module:\*\* PID Controller and Motor Speed Simulation  

\*\*Language:\*\* Python 3  

\*\*Testing:\*\* Python unittest  

\*\*Status:\*\* PID Simulation Completed



\---



\## 1. Project Overview



This project focuses on developing a PID (Proportional, Integral, Derivative) controller for DC motor speed control.



The main objective is to develop a controller that can maintain motor speed at a desired setpoint with minimum steady-state error, zero overshoot, and stable response.



The project includes:

\- PID controller development.

\- Integral anti-windup protection.

\- Derivative response calculation.

\- Output saturation limits.

\- PID simulation.

\- Performance analysis.

\- Automated unit testing.

\- CSV data export and graphical visualization.



\## 2. Project Structure



```text

robot-rachmat/

│

├── .github/

│   └── workflows/

│       └── ci.yml

│

├── docs/

├── firmware/

├── hardware/

│

├── software/

│   ├── pid\_controller.py

│   ├── pid\_simulation.py

│   └── pid\_analysis.py

│

├── tests/

│   └── test\_pid\_controller.py

│

├── pid\_simulation\_graph.png

├── pid\_simulation\_results.csv

├── pid\_performance\_analysis.png

├── pid\_performance\_report.txt

│

├── README.md

└── .gitignore

```



\## 3. PID Controller Theory



The PID controller consists of three main components:



\*\*Proportional (P)\*\*



Controls the response based on the current error between the target speed and measured speed.



\*\*Integral (I)\*\*



Reduces accumulated steady-state error over time.



\*\*Derivative (D)\*\*



Responds to changes in measurement to improve system damping and reduce sudden response changes.



The PID control equation is:



u(t) = Kp × e(t) + Ki × ∫e(t)dt + Kd × de(t)/dt



Where:

\- Kp = Proportional gain

\- Ki = Integral gain

\- Kd = Derivative gain

\- e(t) = Control error

\- u(t) = Controller output



\## 4. Controller Features



The PID controller includes:



1\. Output Limitation – Prevents output from exceeding configured limits.

2\. Integral Anti-Windup – Prevents excessive integral accumulation during output saturation.

3\. Derivative on Measurement – Reduces derivative kick.

4\. Integral Limitation – Limits accumulated integral values.

5\. Reset Function – Resets controller internal states.

6\. Invalid Time Protection – Rejects zero or negative sampling intervals.



\## 5. Simulation Configuration



The simulation uses the following reference:



| Parameter | Value |

|---|---:|

| Target Speed | 100 RPM |

| Simulation Duration | 30 seconds |

| Total Samples | 3,000 |

| Sampling Interval | 0.01 seconds |



\## 6. PID Simulation Results



The simulation produced the following results:



| Performance Parameter | Result |

|---|---:|

| Setpoint | 100 RPM |

| Final Output | 99.96 RPM |

| Average Final Output | 99.94 RPM |

| Overshoot | 0.00% |

| Steady-State Error | 0.062 RPM |

| Rise Time | 7.150 s |

| Settling Time | 13.940 s |



\### Performance Evaluation



The simulation achieved a stable response and reached the target speed with very low steady-state error.



The measured overshoot was 0%, indicating that the simulated output did not exceed the target speed.



The settling time indicates that the controller requires additional time to enter and remain within the defined settling band.



\*\*Evaluation: GOOD – Meets the basic simulation performance criteria.\*\*



\## 7. Automated Unit Testing



The PID controller was tested using Python unittest.



Test coverage includes:



\- PID output calculation.

\- Positive error response.

\- Negative error response.

\- Zero error response.

\- Integral response.

\- Integral limits.

\- Anti-windup protection.

\- Derivative response.

\- Output saturation.

\- Invalid time interval.

\- Controller reset.



Latest test result:



\*\*11 Tests Passed – 0 Failures\*\*



\## 8. How to Run the Project



Install the required plotting library:



```bash

py -m pip install matplotlib

```



Run PID simulation:



```bash

py software/pid\_simulation.py

```



Run performance analysis:



```bash

py software/pid\_analysis.py

```



Run automated tests:



```bash

py -m unittest discover -s tests -v

```



\## 9. Project Output



The project generates:



\- `pid\_simulation\_graph.png` – PID response graph.

\- `pid\_simulation\_results.csv` – Simulation data.

\- `pid\_performance\_analysis.png` – Performance analysis graph.

\- `pid\_performance\_report.txt` – Performance evaluation report.



\## 10. Development Status



| Development Stage | Status |

|---|---|

| PID Controller | Completed |

| Anti-Windup Protection | Completed |

| Output Limitation | Completed |

| Unit Testing | Passed |

| PID Simulation | Completed |

| Performance Analysis | Completed |

| CSV Data Export | Completed |

| Graph Visualization | Completed |

| Hardware Integration | Planned |

| Physical Motor Testing | Planned |

| Real-Time PID Tuning | Planned |



\## 11. Future Development



Future development will focus on:



1\. Integrating the PID controller with a physical DC motor.

2\. Implementing encoder feedback for actual speed measurement.

3\. Tuning PID parameters using real motor response.

4\. Testing motor speed stability under different loads.

5\. Integrating the controller with the robot motion control system.

6\. Evaluating real-time performance and control accuracy.



\## 12. Conclusion



The PID controller development and software simulation have been successfully completed.



The controller passed all 11 automated unit tests and achieved a final simulated output of 99.96 RPM against a target of 100 RPM.



The next development stage is hardware integration and validation using an actual DC motor and encoder feedback.



\---



\*\*Repository:\*\* robot-rachmat  

\*\*Platform:\*\* GitHub  

\*\*Project Status:\*\* Software Simulation Completed

