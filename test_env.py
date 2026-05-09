import cv2
import tkinter as tk
from PIL import Image, ImageTk
import numpy as np

print("Imports successful")
try:
    face_cascade = cv2.CascadeClassifier('face_cascade.xml')
    if face_cascade.empty():
        print("Error: face_cascade.xml not found or empty")
    else:
        print("OpenCV Cascade loaded")
    
    root = tk.Tk()
    print("Tkinter initialized")
    root.withdraw() # Don't show window
    root.after(100, root.destroy)
    root.mainloop()
    print("Tkinter mainloop worked")
except Exception as e:
    print(f"Error during execution: {e}")
