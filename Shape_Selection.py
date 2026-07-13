import json
import sys
import time
import tkinter as tk
from PIL import Image, ImageTk
import pyautogui

def set_dpi_scaling():
    if sys.platform == "win32":
        import ctypes
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass

class ShapeSelector:
    def __init__(self, root, displayIMG, scale_x, scale_y):
        self.root = root
        self.displayIMG = displayIMG
        self.scale_x = scale_x
        self.scale_y = scale_y
        self.points = []

        self.tk_image = ImageTk.PhotoImage(displayIMG)
        self.canvas = tk.Canvas(root, width = displayIMG.width, height = displayIMG.height, cursor = "cross")
        self.canvas.pack()
        self.canvas.create_image(0, 0, anchor = "nw", image = self.tk_image)
        self.draw_instructions()

        self.canvas.bind("<Button-1>", self.on_click)
        root.bind("<Return>", self.on_finish)
        root.bind("<Escape>", self.on_quit)
    
    def draw_instructions(self):
        self.canvas.create_text(10, 10, anchor = "nw", text = "Click and drag to draw the area | Enter to finish | Escape to quit", fill = "white", font = ("Arial", 12, "bold"))

    def on_press(self, event):
        self.start = (event.x, event.y)
        if self.rect_id:
            self.canvas.delete(self.rect_id)
        self.rect_id = self.canvas.create_rectangle(event.x, event.y, event.x, event.y, outline = "red", width = 2)

    def on_drag(self, event):
        if self.start and self.rect_id:
            x0, y0 = self.start
            self.canvas.coords(self.rect_id, x0, y0, event.x, event.y)

    def on_release(self, event):
        if self.start:
            x0, y0 = self.start
            self.final_rect = (min(x0, event.x), min(y0, event.y), max(x0, event.x), max(y0, event.y))
    
    def on_reset(self, event):
        self.start = None
        self.final_rect = None
        if self.rect_id:
            self.canvas.delete(self.rect_id)
            self.rect_id = None
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor = "new", image = self.tk_image)
        self._draw_instructions()
    
    def on_finish(self, event):
        if not self.final_rect:
            print("Please select a rectangular area before continuing.")
            return
        
        x0, y0, x1, y1 = self.final_rect
        left, top = round(x0 * self.scale_x), round(y0 * self.scale_y)
        right, bottom = round(x1 * self.scale_x), round(y1 * self.scale_y)
        bbox = {"left": left, "top": top, "right": right, "bottom": bottom}

        with open("shape_selection.json", "w") as f:
            json.dump(bbox, f, indent = 2)
        
        self.root.after(800, self.root.destroy)

def main():
    set_dpi_scaling()
    print("Taking a screenshot in 5 seconds")
    time.sleep(5)
    screenshot = pyautogui.screenshot()

    root = tk.Tk()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    scale_x = screenshot.width / screen_width
    scale_y = screenshot.height / screen_height
    displayIMG = screenshot.resize((screen_width, screen_height))

    root.attributes("-fullscreen", True)
    RectangleSelector = ShapeSelector(root, displayIMG, scale_x, scale_y)
    root.mainloop()

if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        input("Press Enter to exit")