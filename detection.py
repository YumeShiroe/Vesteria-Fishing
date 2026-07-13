import json
import ctypes
import mss
import numpy as np
import cv2

ctypes.windll.shcore.SetProcessDpiAwareness(2)

with mss.mss() as sct:
    monitor = sct.monitors[1]
    screenshot = np.array(sct.grab(monitor))[:, :, :3]

rectangle = cv2.selectROI("Drag the box around the minigame area and press ENTER", screenshot, showCrosshair = True)
cv2.destroyAllWindows()

x, y, w, h = rectangle
if w == 0 or h == 0:
    print("No area selected. Exiting")
else:
    region = {"left": int(x), "top": int(y), "width": int(w), "height": int(h)}
    with open("region.json", "w") as f:
        json.dump(region, f, indent = 2)
    print(f"Region saved to region.json: {region}")
