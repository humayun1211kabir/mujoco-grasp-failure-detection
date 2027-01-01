import mujoco
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import grasp

results = Path(__file__).resolve().parent.parent / "results"

df = pd.read_csv(results / "grasp_trials.csv")

model = grasp.model
data = grasp.data

renderer = mujoco.Renderer(model, height=360, width=480)

camera = mujoco.MjvCamera()
camera.lookat[:] = [0, 0, 0.13]
camera.distance = 0.45
camera.azimuth = 90
camera.elevation = -20

frames = []
original_phase = grasp.phase

try:
    font = ImageFont.truetype("arial.ttf", 18)
except OSError:
    font = ImageFont.load_default()


def capture_frame(label):
    renderer.update_scene(data, camera=camera)

    frame = Image.fromarray(renderer.render()).copy()
    draw = ImageDraw.Draw(frame)

    draw.rectangle((0, 0, 480, 55), fill="white")
    draw.text((10, 5), label, fill="black", font=font)

    height = float(data.body("cube").xpos[2])

    draw.text(
        (10, 28),
        f"Cube height: {height * 100:.2f} cm",
        fill="black",
        font=font
    )

    frames.append(frame)


def animated_phase(z, closure, seconds):
    start = data.ctrl.copy()
    target = np.array([z, closure, closure])
    steps = round(seconds / model.opt.timestep)

    heights = []

    for k in range(steps):
        a = min(1.0, (k + 1) / max(1, steps * .6))

        data.ctrl[:] = start + a * (target - start)

        mujoco.mj_step(model, data)

        heights.append(float(data.body("cube").xpos[2]))

        if (k + 1) % 20 == 0:
            capture_frame(label)

    return heights


grasp.phase = animated_phase

try:
    for trial_number in [1, 11]:

        row = df[df["trial"] == trial_number].iloc[0]

        outcome = "SUCCESS" if row["success"] else "FAILURE"

        label = f"Trial {trial_number}: {outcome}"

        result = grasp.run_trial(float(row["x"]), float(row["y"]))

        assert result["success"] == row["success"]
        assert np.isclose(result["final_z"], row["final_z"])

        capture_frame(label)

        frames.extend([frames[-1].copy() for _ in range(25)])

        print(label, "- simulation completed")

finally:
    grasp.phase = original_phase
    renderer.close()


frames[0].save(
    results / "grasp_demo.gif",
    save_all=True,
    append_images=frames[1:],
    duration=40,
    loop=0
)

print("Demonstration saved successfully!")
print(results / "grasp_demo.gif")