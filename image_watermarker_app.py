import tkinter as tk
from tkinter import PhotoImage

class ImageWatermarker:
    def __init__(self):
        self.parent = tk.Tk()
        self.parent.title("Watermark_App")
        self.parent.configure(background="light blue")
        self.parent.geometry("300x300+50+50")
        
        self.button = tk.Button(self.parent,
                                    text="Select Image!",     
                                    width=10,
                                    height=3,
                                    bg="white",
                                    fg="black",)
        self.button.pack(padx=110, pady=110)




    def run(self):
        self.parent.mainloop()
    

