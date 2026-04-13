from tkinter import messagebox
from PIL import Image
import numpy as np
import cv2

class Detector:
    def apply_canny(self):
        if self.image is None:
            messagebox.showwarning("Внимание", "Сначала загрузите изображение.")
            return

        img_cv = cv2.cvtColor(np.array(self.image), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        low = self.canny_low.get()
        high = self.canny_high.get()
        edges = cv2.Canny(gray, low, high)
        edges_pil = Image.fromarray(edges)
        edges_pil = edges_pil.convert("RGB")
        self.image = edges_pil
        self.update_display(self.image)

    def apply_roberts(self):
        if self.image is None:
            messagebox.showwarning("Внимание", "Сначала загрузите изображение.")
            return

        img_cv = cv2.cvtColor(np.array(self.image), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        kernel_x = np.array([[1, 0], [0, -1]], dtype=np.float32)
        kernel_y = np.array([[0, 1], [-1, 0]], dtype=np.float32)
        gx = cv2.filter2D(gray.astype(np.float32), -1, kernel_x)
        gy = cv2.filter2D(gray.astype(np.float32), -1, kernel_y)
        edges = np.sqrt(gx**2 + gy**2)
        edges = np.clip(edges, 0, 255).astype(np.uint8)
        edges_pil = Image.fromarray(edges)
        edges_pil = edges_pil.convert("RGB")
        self.image = edges_pil
        self.update_display(self.image)