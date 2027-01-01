# Grasp Failure Detection Using MuJoCo

**Author:** Humayun Kabir  
**Lab:** Medical Robotics & Simulation Lab (MRSL)  
**Organisation:** ResearchBuddy AI  
**Assignment:** Task 2 – Grasp Failure Detection

## 1. Project Overview

This project implements an automated grasp success and
failure detection system using MuJoCo physics simulation.

A simplified two-finger robotic gripper attempts to grasp,
lift and hold a dynamic cube at different initial positions.

## 2. Research Question

Can a program distinguish a successful lift from a failed
grasp using simulation state?

## 3. Software and Tools

- Python 3.12.10
- MuJoCo 4.2.0
- NumPy
- Pandas
- Matplotlib
- Pillow
- Visual Studio Code

## 4. Methodology

Each grasp follows five phases:

1. Settle: 0.4 seconds
2. Descend: 0.8 seconds
3. Close: 0.6 seconds
4. Lift: 0.9 seconds
5. Hold: 0.4 seconds

A grasp is successful if the cube remains at least
0.05 metres above its initial centre height throughout
the entire holding phase.

Left and right finger contacts are recorded separately.

Twenty reproducible trials were conducted using random
seed 42, including ten near-centre and ten off-centre
cube positions.

The original gripper simulation parameters were retained.

## 5. Experimental Results

| Cube position | Trials | Successes | Failures | Success rate |
|---|---:|---:|---:|---:|
| Near-centre | 10 | 10 | 0 | 100% |
| Off-centre | 10 | 0 | 10 | 0% |
| Overall | 20 | 10 | 10 | 50% |

All three required evaluator tests passed.

### Observed Failure Modes

1. Missed grasp: Six failed trials showed no finger contact
   at the end of closing.

2. Single-sided contact: Four failed trials showed contact
   with only one finger at the end of closing.

All failed trials lost or lacked both finger contacts
at the end of the holding phase.

## 6. Results Visualisation

### Cube Height Over Time

![Height vs Time](results/height_vs_time.png)

### Grasp Success Rate

![Success Rate](results/success_rate.png)

## 7. Simulation Demonstration

![Grasp Demonstration](results/grasp_demo.gif)

The demonstration replays successful trial 1 and failed
trial 11 using their original experimental positions.

## 8. Reproduction Instructions

Run the following commands from the project root
using Windows Command Prompt:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Run the evaluator tests and centred grasp:

```cmd
python task2\grasp.py
```

Generate the experimental dataset:

```cmd
python task2\experiment.py
```

Generate graphs and height samples:

```cmd
python task2\plots.py
```

Generate the demonstration:

```cmd
python task2\demo.py
```

## 9. Limitations

- Only 20 experimental trials were conducted.
- The gripper has a simplified vertical structure.
- Only one object shape and mass were investigated.
- The controller uses fixed actuator position targets.
- No adaptive grasp correction or machine learning
  was implemented.
- Results have not been validated on a physical robot.

## 10. Conclusion

The hold-based evaluator consistently distinguished
successful and failed grasps in the tested simulation
conditions.

The results demonstrate the importance of object alignment
and bilateral finger contact for stable grasping.

Future work could investigate adaptive grasp correction
and learning from failed grasp attempts.

## 11. AI Assistance

Some assistance from AI tools was used during the completion of this assignment.


