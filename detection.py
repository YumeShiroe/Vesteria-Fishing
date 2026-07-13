import json
import ctypes
import mss
import numpy as np
import time
import tkinter as tk
import cv2

ctypes.windll.shcore.SetProcessDpiAwareness(2)

console = ctypes.windll.kernel32.GetConsoleWindow()
SW_MINIMIZE = 6
SW_RESTORE = 9

# UI 

ui = tk.Tk()
ui.title("Vesteria Fishing")
ui.attributes("-topmost", True)

button = tk.Button(ui, text = "Select fishing area", command = ui.destroy)
button.pack(padx = 40, pady = 20)

ui.mainloop()

ctypes.windll.user32.ShowWindow(console, SW_MINIMIZE)
time.sleep(0.5)

with mss.mss() as sct:
    monitor = sct.monitors[1]
    screenshot = np.array(sct.grab(monitor))[:, :, :3]

ctypes.windll.user32.ShowWindow(console, SW_RESTORE)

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
