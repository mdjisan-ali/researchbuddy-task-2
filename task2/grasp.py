
import mujoco
import numpy as np

# Load simulation
model = mujoco.MjModel.from_xml_path("gripper.xml")
data = mujoco.MjData(model)


def reset_cube(x, y):
    mujoco.mj_resetData(model, data)

    j = model.joint("cube_free").qposadr[0]
    data.qpos[j:j+3] = [x, y, 0.025]

    mujoco.mj_forward(model, data)


def phase(z, closure, seconds):
    start = data.ctrl.copy()
    target = np.array([z, closure, closure])

    steps = round(seconds / model.opt.timestep)
    heights = []

    for k in range(steps):
        a = min(1.0, (k + 1) / max(1, steps * 0.6))

        data.ctrl[:] = start + a * (target - start)

        mujoco.mj_step(model, data)

        heights.append(float(data.body("cube").xpos[2]))

    return heights


def grasp_success(initial_z, hold_heights):
    if len(hold_heights) == 0:
        return False

    return min(hold_heights) >= initial_z + 0.05


def check_contacts():
    cube_id = model.geom("cube_geom").id
    left_id = model.geom("left_pad").id
    right_id = model.geom("right_pad").id

    left_contact = False
    right_contact = False

    for i in range(data.ncon):
        c = data.contact[i]

        pair = {c.geom1, c.geom2}

        if pair == {cube_id, left_id}:
            left_contact = True

        if pair == {cube_id, right_id}:
            right_contact = True

    return left_contact, right_contact


def run_trial(x, y):
    reset_cube(x, y)

    # Settle
    phase(0, 0, 0.4)

    initial_z = float(data.body("cube").xpos[2])

    # Descend
    h1 = phase(-0.08, 0, 0.8)

    # Close fingers
    h2 = phase(-0.08, 0.03, 0.6)

    # Lift
    h3 = phase(0.10, 0.03, 0.9)

    # Hold
    hold = phase(0.10, 0.03, 0.4)

    left_contact, right_contact = check_contacts()

    final_z = float(data.body("cube").xpos[2])
    min_hold_z = min(hold) if hold else 0.0

    success = grasp_success(initial_z, hold)

    return {
        "x": x,
        "y": y,
        "initial_z": initial_z,
        "final_z": final_z,
        "min_hold_z": min_hold_z,
        "left_contact": left_contact,
        "right_contact": right_contact,
        "success": success,
        "samples": h1 + h2 + h3 + hold
    }


# Quick test
if __name__ == "__main__":
    result = run_trial(0.0, 0.0)

    print("Initial height:", result["initial_z"])
    print("Final height:", result["final_z"])
    print("Minimum hold height:", result["min_hold_z"])
    print("Left contact:", result["left_contact"])
    print("Right contact:", result["right_contact"])
    print("Grasp success:", result["success"])

