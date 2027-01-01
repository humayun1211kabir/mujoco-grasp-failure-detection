import mujoco
import numpy as np
from pathlib import Path

model = mujoco.MjModel.from_xml_path(
    str(Path(__file__).with_name("gripper.xml"))
)
data = mujoco.MjData(model)


def reset_cube(x, y):
    mujoco.mj_resetData(model, data)
    j = model.joint("cube_free").qposadr[0]
    data.qpos[j:j+3] = [x, y, .025]
    mujoco.mj_forward(model, data)


def phase(z, closure, seconds):
    start = data.ctrl.copy()
    target = np.array([z, closure, closure])
    steps = round(seconds / model.opt.timestep)

    heights = []

    for k in range(steps):
        a = min(1.0, (k + 1) / max(1, steps * .6))
        data.ctrl[:] = start + a * (target - start)
        mujoco.mj_step(model, data)
        heights.append(float(data.body("cube").xpos[2]))

    return heights


def pad_contacts():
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

def grasp_success(initial_z, hold_heights):
    if len(hold_heights) == 0:
        return False

    return min(hold_heights) >= initial_z + 0.05

def run_trial(x, y):
    reset_cube(x, y)

    phase(0, 0, .4)
    initial_z = float(data.body("cube").xpos[2])

    phase(-.08, 0, .8)
    phase(-.08, .03, .6)

    closing_left, closing_right = pad_contacts()

    phase(.10, .03, .9)
    hold = phase(.10, .03, .4)

    left_contact, right_contact = pad_contacts()

    return {
        "x": x,
        "y": y,
        "initial_z": initial_z,
        "final_z": hold[-1],
        "min_hold_z": min(hold),
        "closing_left": closing_left,
        "closing_right": closing_right,
        "left_contact": left_contact,
        "right_contact": right_contact,
        "success": grasp_success(initial_z, hold)
    }


if __name__ == "__main__":
    result = run_trial(0.0, 0.0)

    for key, value in result.items():
        print(f"{key}: {value}")

assert grasp_success(.025, [.08, .09, .085])
assert not grasp_success(.025, [.09, .04, .025])
assert not grasp_success(.025, [])

print("All evaluator tests passed!")