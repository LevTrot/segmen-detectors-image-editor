import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import numpy as np
import cv2

class Search:
    def detect_keypoints(self):
        if not hasattr(self, 'image'):
            messagebox.showwarning("Внимание", "Сначала загрузите изображение.")
            return

        img = np.array(self.image)
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        orb = cv2.ORB_create(nfeatures=500)
        keypoints = orb.detect(gray, None)
        key_img = cv2.drawKeypoints(img, keypoints, None, color=(0, 255, 0), flags=0)
        key_pil = Image.fromarray(key_img)
        display_img = key_pil.copy()
        display_img.thumbnail((600, 400))
        photo = ImageTk.PhotoImage(display_img)
        for widget in self.third_frame.winfo_children():
            widget.destroy()
        label = tk.Label(self.third_frame, image=photo, bg="#202020")
        label.image = photo
        label.pack(pady=10)
        info = tk.Label(self.third_frame, text=f"Найдено ключевых точек: {len(keypoints)}", fg="gray")
        info.pack(pady=5)
        self.keypoints_image = key_pil

    def detect_license_plate(self):
        if not hasattr(self, 'image'):
            messagebox.showwarning("Внимание", "Сначала загрузите изображение.")
            return

        img = np.array(self.image)
        gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        edges = cv2.Canny(blurred, 100, 200)

        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        plate_candidate = None
        max_area = 0

        for contour in contours:
            approx = cv2.approxPolyDP(contour, 0.02 * cv2.arcLength(contour, True), True)
            if len(approx) == 4:
                x, y, w, h = cv2.boundingRect(approx)
                aspect_ratio = w / float(h)
                
                if 2 < aspect_ratio < 5 and w * h > max_area:
                    plate_candidate = (x, y, w, h)
                    max_area = w * h

        for widget in self.third_frame.winfo_children():
            widget.destroy()

        if plate_candidate:
            x, y, w, h = plate_candidate
            plate_crop = img[y:y+h, x:x+w]
            plate_pil = Image.fromarray(plate_crop)

            display_img = plate_pil.copy()
            display_img.thumbnail((600, 400))
            photo = ImageTk.PhotoImage(display_img)

            label = tk.Label(self.third_frame, image=photo, bg="#202020")
            label.image = photo
            label.pack(pady=10)

            tk.Label(self.third_frame, text="Обнаружен возможный номер", fg="gray").pack(pady=5)

            self.plate_image = plate_pil
        else:
            tk.Label(self.third_frame, text="Номер не найден", fg="red").pack(pady=10)