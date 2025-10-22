import tkinter as tk
from tkinter import filedialog, messagebox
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
                    width=15,
                    height=2,
                    bg="white",
                    fg="black",
                    command=self.open_image).pack(padx=110, pady=110)


    def open_image(self):
        file_path = filedialog.askopenfilename(title="Select an Image", 
                                           filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.bmp")])
        if file_path:
            self.image = Image.open(file_path)
            self.display_image(file_path)

    def display_image(self, file_path):
        new_window = tk.Toplevel(self.parent)  # Create a new window
        new_window.title("Add Watermark")
        new_window.geometry("700x600")  

        image_copy = self.image.copy()
        image_copy.thumbnail((600, 400))
        self.tk_image = ImageTk.PhotoImage(image_copy)


        canvas = tk.Canvas(new_window, width=600, height=400, bg="white")
        canvas.pack(pady=10)
        canvas.create_image(300, 200, image=self.tk_image)
        canvas.image = self.tk_image  # keep reference

        # --- Entry for text watermark ---
        text_entry = tk.Entry(new_window, width=40)
        text_entry.pack(pady=10)
        text_entry.insert(0, "Enter watermark text") 


        def add_watermark():
            text = text_entry.get().strip()
            if not text:
                messagebox.showerror("Error", "Enter watermark text!")
                return

            watermarked = image_copy.copy()
            draw = ImageDraw.Draw(watermarked)
            font = ImageFont.load_default()
            bbox = draw.textbbox((0, 0), text, font=font)
            textwidth = bbox[2] - bbox[0]
            textheight = bbox[3] - bbox[1]

            x = watermarked.width - textwidth - 10
            y = watermarked.height - textheight - 10
            draw.text((x, y), text, font=font, fill=(255, 255, 255, 128))

            new_image = ImageTk.PhotoImage(watermarked)
            canvas.delete("all")
            canvas.create_image(300, 200, image=new_image)
            canvas.image = new_image

            save_image = messagebox.askyesno("Save", "Do you want to save the watermarked image?")
            if save_image:
                save_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Files", "*.png"), ("JPEG Files", "*.jpg;*.jpeg")])
                if save_path:
                    watermarked.save(save_path)
                    messagebox.showinfo("Saved", f"Image saved at:\n{save_path}")

        tk.Button(
            new_window,
            text="Add Watermark",
            bg="green",
            fg="white",
            width=20,
            command=add_watermark).pack(pady=10)

    def run(self):
        self.parent.mainloop()
    

