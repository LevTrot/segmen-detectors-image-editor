from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

class Display:
    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff")]
        )
        if not file_path:
            return

        try:
            img = Image.open(file_path).convert("RGB")
            self.original_image = img.copy()
            self.image = img.copy()
            self.image_path = file_path
            display_img = self.image.copy()
            display_img.thumbnail((600, 400))
            photo = ImageTk.PhotoImage(display_img)
            self.image_label.configure(image=photo)
            self.image_label.image = photo
            self.show_image_info(file_path, self.image)

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить изображение:\n{e}")


    def show_image_info(self, path, img):
        file_name = os.path.basename(path)
        width, height = img.size
        info = f"{file_name} — {width}×{height}px"
        self.image_info_label.config(text=info)

    def reset_image(self):
        if self.original_image is None:
            return
        
        self.image = self.original_image.copy()
        display_img = self.image.copy()
        display_img.thumbnail((600, 400))
        photo = ImageTk.PhotoImage(display_img)
        self.image_label.configure(image=photo)
        self.image_label.image = photo

    def save_image(self):
        if self.image is None:
            messagebox.showwarning("Внимание", "Нет изображения для сохранения.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("BMP files", "*.bmp"),
                ("TIFF files", "*.tiff"),
                ("GIF files", "*.gif")
            ]
        )

        if not file_path:
            return
        
        try:
            self.image.save(file_path)
            messagebox.showinfo("Успех", f"Изображение сохранено:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить изображение:\n{e}")

    def update_display(self, img):
        display_img = img.copy()
        display_img.thumbnail((600, 400))
        photo = ImageTk.PhotoImage(display_img)
        self.image_label.configure(image=photo)
        self.image_label.image = photo