import tkinter as tk
from tkinter import PhotoImage, filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont

class ImageWatermarker:
    def __init__(self):
        self.parent = tk.Tk()
        self.parent.title("Watermark_App")
        self.parent.configure(background="light blue")
        self.parent.geometry("300x300+50+50")
        self.image = None
        self.photo = None
        
        tk.Button(self.parent,
                    text="Select Image!",     
                    width=10,
                    height=3,
                    bg="white",
                    fg="black",
                    command=self.open_image).pack(padx=110, pady=110)

        self.canvas = tk.Canvas(self.parent, width=400, height=300, bg="white")
        self.canvas.pack(pady=10)

        self.text_entry = tk.Entry(self.parent, width=40)
        self.text_entry.pack(pady=5)
        self.text_entry.insert(0, "Enter watermark text")

    def open_image(self):
        file_path = filedialog.askopenfilename(title="Select an Image", 
                                           filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")])
        if file_path:
            self.display_image(file_path)

    def display_image(self, file_path):
        self.image = Image.open(file_path)
        self.image.thumbnail((400, 300))
        self.photo = ImageTk.PhotoImage(self.image)

        self.canvas.delete("all")  # Clear previous
        self.canvas.create_image(200, 150, image=self.photo)  # Show image in center
        self.canvas.image = self.photo 


    def add_watermark(self):
        if not self.image:
            messagebox.showerror("Error", "No image select!")
            return
        
        text = self.text_entry.get().strip()
        if not text:
            messagebox.showerror("Error", "Enter watermark text!")

        watermark_image = self.image.copy()
        draw = ImageDraw.Draw(watermark_image)
        font = ImageFont.load_default()

        


    def run(self):
        self.parent.mainloop()
    

