import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageEnhance, ImageOps
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from detectors import Detector
from display import Display
from search import Search
from segmentation import Segmentation
import os
import datetime
import matplotlib.pyplot as plt
import numpy as np
import cv2

class ImageApp(Detector, Display, Search, Segmentation):
    def __init__(self, root):
        self.root = root
        self.root.title("Image Viewer")
        self.root.state('zoomed')

        self.left_frame = tk.Frame(self.root)
        self.left_frame.grid(row=0, column=0, padx=10, pady=10, sticky="n")

        self.right_frame = tk.Frame(self.root)
        self.right_frame.grid(row=0, column=1, padx=10, pady=10, sticky="n")

        self.third_frame = tk.Frame(self.root)
        self.third_frame.grid(row=0, column=2, padx=10, pady=10, sticky="n")

        self.hist_canvas = None

        self.image_label = tk.Label(self.left_frame, bg="#202020")
        self.image_label.pack(pady=10)

        self.image_info_label = tk.Label(
            self.left_frame,
            text="Изображение не загружено",
            font=("Segoe UI", 10),
            fg="gray"
        )
        self.image_info_label.pack(pady=5)

        load_button = tk.Button(self.right_frame, text="Загрузить изображение", command=self.load_image)
        load_button.pack(pady=5)

        reset_button = tk.Button(self.right_frame, text="Сброс настройки", command=self.reset_image)
        reset_button.pack(pady=5)

        tk.Label(self.right_frame, text="Детектор Canny", font=("Segoe UI", 10, "bold")).pack(pady=(10, 2))

        tk.Label(self.right_frame, text="Нижний порог").pack()
        self.canny_low = tk.Scale(self.right_frame, from_=0, to=255, orient=tk.HORIZONTAL)
        self.canny_low.set(50)
        self.canny_low.pack(fill=tk.X)

        tk.Label(self.right_frame, text="Верхний порог").pack()
        self.canny_high = tk.Scale(self.right_frame, from_=0, to=255, orient=tk.HORIZONTAL)
        self.canny_high.set(150)
        self.canny_high.pack(fill=tk.X)

        canny_button = tk.Button(self.right_frame, text="Применить Canny", command=self.apply_canny)
        canny_button.pack(pady=5, fill=tk.X)

        robertson_button = tk.Button(self.right_frame, text="Применить оператор Робертса", command=self.apply_roberts)
        robertson_button.pack(pady=10)

        tk.Label(self.right_frame, text="Сегментация (K-Means)", font=("Segoe UI", 10, "bold")).pack(pady=(10, 2))
        tk.Label(self.right_frame, text="Количество кластеров (2–20)").pack()
        self.k_clusters = tk.Scale(self.right_frame, from_=2, to=20, orient=tk.HORIZONTAL)
        self.k_clusters.set(5)
        self.k_clusters.pack(fill=tk.X)

        cluster_button = tk.Button(self.right_frame, text="Применить сегментацию", command=self.apply_kmeans)
        cluster_button.pack(pady=5, fill=tk.X)

        keypoints_button = tk.Button(self.right_frame, text="Ключевые точки", command=self.detect_keypoints)
        keypoints_button.pack(pady=10)

        plate_button = tk.Button(self.right_frame, text="Поиск номера", command=self.detect_license_plate)
        plate_button.pack(pady=10)

        save_button = tk.Button(self.right_frame, text="Сохранить изображение", command=self.save_image)
        save_button.pack(pady=10)
    
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageApp(root)
    root.mainloop()
