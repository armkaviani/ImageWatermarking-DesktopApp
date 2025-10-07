import tkinter as tk
from tkinter import PhotoImage

class ImageWatermarker:
    def __init__(self):
        self.parent = tk.Tk()
        self.parent.title("Watermark_App")
        self.parent.configure(background="light blue")
        self.parent.geometry("300x300+50+50")


    def run(self):
        self.parent.mainloop()
    

