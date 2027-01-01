# Task 2: Robotic Grasp Simulation

## 1. Project Objective
The objective of this project is to develop a robotic gripper simulation using MuJoCo and evaluate grasp success and failure using physics-based measurements.

## 2. Software and Libraries
- Python 3.11
- MuJoCo
- NumPy
- Pandas
- Matplotlib

## 3. Project Structure
- `task2/gripper.xml`
- `task2/grasp.py`
- `task2/experiment.py`
- `results/grasp_trials.csv`
- `results/height_samples.csv`
- `results/success_height.png`
- `results/success_rate.png`

## 4. Experiment Procedure
1. Reset cube position.
2. Descend the gripper.
3. Close both fingers.
4. Lift the cube.
5. Hold for 0.4 seconds.

## 5. Success Criterion
A grasp is successful if the cube remains at least 0.05 m above its initial height throughout the hold phase.

## 6. Experimental Results

Total trials: 20

| Position | Trials | Success Rate |
|---|---:|---:|
| Near-centre | 10 | 100% |
| Off-centre | 10 | 0% |

## 7. Limitations
The experiment uses a simplified gripper model and a limited set of cube positions. Results depend on contact physics and gripper geometry.

## 8. AI Assistance
AI assistance(chatgpt) was used for code development, debugging and documentation. Experimental results were generated using MuJoCo simulation.