import json
import ctypes
import time
import mss
import numpy as np
import cv2

ctypes.windll.shcore.SetProcessDpiAwareness(2)

with open("region.json", "r") as f:
    region = json.load(f)

with mss.mss() as sct:
    last_time = time.time()
    while True:
        frame = np.array(sct.grab(region))[:, :, :3]

        # checking for frequency
        now = time.time()
        fps = 1 / (now - last_time)
        last_time = now

        # display fps
        display = frame.copy()
        cv2.putText(display, f"FPS: {fps:.0f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Live Capture - Press ESC to quit", display)
        if cv2.waitKey(1) & 0xFF == 27:
            break

cv2.destroyAllWindows()