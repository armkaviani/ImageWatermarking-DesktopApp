import tkinter as tk
from tkinter import PhotoImage

class ImageWatermarker:
    def __init__(self):
        self.parent = tk.Tk()
        self.parent.title("Watermark_App")
        self.parent.configure(background="light blue")
        self.parent.geometry("300x300+50+50")
        
        tk.Button(self.parent,
                    text="Select Image!",     
                    width=10,
                    height=3,
                    bg="white",
                    fg="black",).pack(padx=110, pady=110)

        self.canvas = tk.Canvas(self.parent, width=400, height=300, bg="white")
        self.canvas.pack(pady=10)



    def run(self):
        self.parent.mainloop()
    

