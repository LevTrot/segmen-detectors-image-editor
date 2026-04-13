import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import numpy as np
import cv2

class Segmentation:
    def apply_kmeans(self):
        if not hasattr(self, 'image'):
            messagebox.showwarning("Внимание", "Сначала загрузите изображение.")
            return
        
        n_clusters = self.k_clusters.get() 
        img = np.array(self.image)
        pixel_data = img.reshape((-1, 3))
        pixel_data = np.float32(pixel_data)
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)
        _, labels, centers = cv2.kmeans(pixel_data, n_clusters, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
        centers = np.uint8(centers)
        segmented_data = centers[labels.flatten()]
        segmented_image = segmented_data.reshape(img.shape)
        segmented_pil = Image.fromarray(segmented_image)
        display_img = segmented_pil.copy()
        display_img.thumbnail((600, 400))
        photo = ImageTk.PhotoImage(display_img)
        if hasattr(self, 'segmented_label'):
            self.segmented_label.configure(image=photo)
            self.segmented_label.image = photo
        else:
            self.segmented_label = tk.Label(self.third_frame, image=photo, bg="#202020")
            self.segmented_label.image = photo
            self.segmented_label.pack(pady=10)
        self.segmented_image = segmented_pil
        if hasattr(self, 'segmentation_info_label'):
            self.segmentation_info_label.config(text=f"Количество кластеров: {n_clusters}")
        else:
            self.segmentation_info_label = tk.Label(
                self.third_frame,
                text=f"Количество кластеров: {n_clusters}",
                font=("Segoe UI", 10),
                fg="gray"
            )
            self.segmentation_info_label.pack(pady=5)