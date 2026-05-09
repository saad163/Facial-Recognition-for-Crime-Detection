import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import threading
import shutil
import time
import csv
import numpy as np
import ntpath
import os
import collections
from facerec import *
from register import *
from face_detection import *
from handler import *

# Set appearances
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sentinel - Facial Recognition Crime Detection")
        self.geometry("1200x800")

        # Configure grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Variables
        self.active_page = None
        self.thread_event = None
        self.webcam = None
        self.img_label = None
        self.img_list = []
        self.current_slide = -1
        self.name_buffer = collections.deque(maxlen=10)

        # Create sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=240, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(6, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="SENTINEL AI", font=ctk.CTkFont(size=24, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        self.subtitle_label = ctk.CTkLabel(self.sidebar_frame, text="Security Dashboard", font=ctk.CTkFont(size=12))
        self.subtitle_label.grid(row=1, column=0, padx=20, pady=(0, 20))

        self.home_button = ctk.CTkButton(self.sidebar_frame, text="Dashboard", command=self.show_dashboard, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.home_button.grid(row=2, column=0, padx=20, pady=5, sticky="ew")

        self.register_button = ctk.CTkButton(self.sidebar_frame, text="Add Criminal", command=self.show_register, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.register_button.grid(row=3, column=0, padx=20, pady=5, sticky="ew")

        self.surveillance_button = ctk.CTkButton(self.sidebar_frame, text="Live Surveillance", command=self.show_live_surveillance, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.surveillance_button.grid(row=4, column=0, padx=20, pady=5, sticky="ew")

        self.video_button = ctk.CTkButton(self.sidebar_frame, text="Video Analysis", command=self.show_video_analysis, fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"), anchor="w")
        self.video_button.grid(row=5, column=0, padx=20, pady=5, sticky="ew")

        self.appearance_mode_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=7, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["Dark", "Light", "System"], command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=8, column=0, padx=20, pady=(10, 20))

        # Main content area
        self.main_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="transparent")
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)

        self.show_dashboard()

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def clear_main_frame(self):
        if self.thread_event:
            self.thread_event.set()
        if self.webcam:
            self.webcam.release()
            
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        
        self.img_label = None

    def show_dashboard(self):
        self.clear_main_frame()
        
        dash_container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        dash_container.pack(fill="both", expand=True)

        welcome_label = ctk.CTkLabel(dash_container, text="System Dashboard", font=ctk.CTkFont(size=32, weight="bold"))
        welcome_label.pack(pady=(20, 40))

        stats_frame = ctk.CTkFrame(dash_container, fg_color="transparent")
        stats_frame.pack(fill="x", padx=40)
        stats_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Mock Stats
        self.create_stat_card(stats_frame, "Registered Profiles", "24", 0)
        self.create_stat_card(stats_frame, "Detections Today", "152", 1)
        self.create_stat_card(stats_frame, "System Status", "Active", 2)

        info_box = ctk.CTkTextbox(dash_container, height=200)
        info_box.pack(fill="both", padx=40, pady=40)
        info_box.insert("0.0", "System Logs:\n\n[INFO] AI Engine Initialized...\n[INFO] LBPH Model Loaded...\n[INFO] Surveillance Ready...")
        info_box.configure(state="disabled")

    def create_stat_card(self, parent, title, value, col):
        card = ctk.CTkFrame(parent, height=150, corner_radius=15)
        card.grid(row=0, column=col, padx=10, pady=10, sticky="nsew")
        
        t_label = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=14))
        t_label.pack(pady=(20, 5))
        
        v_label = ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=28, weight="bold"), text_color="#1f6aa5")
        v_label.pack(pady=(5, 20))

    def show_register(self):
        self.clear_main_frame()
        self.img_list = []
        
        container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        container.pack(fill="both", expand=True)

        header = ctk.CTkLabel(container, text="Register New Criminal Profile", font=ctk.CTkFont(size=24, weight="bold"))
        header.pack(pady=20)

        split_frame = ctk.CTkFrame(container, fg_color="transparent")
        split_frame.pack(fill="both", expand=True, padx=20)
        split_frame.grid_columnconfigure(0, weight=1)
        split_frame.grid_columnconfigure(1, weight=1)

        # Left: Image Selection
        left_side = ctk.CTkFrame(split_frame)
        left_side.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        self.preview_label = ctk.CTkLabel(left_side, text="No Images Selected", height=300)
        self.preview_label.pack(pady=20, padx=20)

        self.select_btn = ctk.CTkButton(left_side, text="Select Images (Min 5)", command=self.handle_select_images)
        self.select_btn.pack(pady=10)

        # Right: Details Form
        right_side = ctk.CTkFrame(split_frame)
        right_side.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        fields = ["Name", "Father's Name", "Gender", "DOB (yyyy-mm-dd)", "Crimes"]
        self.entries = {}
        
        for field in fields:
            lbl = ctk.CTkLabel(right_side, text=field)
            lbl.pack(pady=(10, 0), padx=20, anchor="w")
            entry = ctk.CTkEntry(right_side, placeholder_text=f"Enter {field}")
            entry.pack(pady=(0, 10), padx=20, fill="x")
            self.entries[field] = entry

        self.reg_btn = ctk.CTkButton(right_side, text="Complete Registration", command=self.handle_registration, fg_color="green", hover_color="#006400")
        self.reg_btn.pack(pady=30, padx=20, fill="x")

    def handle_select_images(self):
        filetypes = [("Images", "*.jpg *.jpeg *.png")]
        path_list = filedialog.askopenfilenames(title="Select Face Samples", filetypes=filetypes)
        
        if len(path_list) < 5:
            messagebox.showerror("Selection Error", "Please select at least 5 images.")
            return

        self.img_list = [cv2.imread(p) for p in path_list]
        first_img = self.img_list[0]
        self.update_preview(first_img)

    def update_preview(self, cv_img):
        img = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        img = ctk.CTkImage(light_image=img, dark_image=img, size=(300, 300))
        self.preview_label.configure(image=img, text="")

    def handle_registration(self):
        if not self.img_list:
            messagebox.showerror("Error", "Please select images first.")
            return

        data = {k: v.get() for k, v in self.entries.items()}
        if any(not v for v in data.values()):
            messagebox.showerror("Error", "All fields are required.")
            return

        # Backend logic call (Preserved)
        path = os.path.join('face_samples', "temp_criminal")
        if not os.path.isdir(path): os.mkdir(path)

        no_face = []
        for i, img in enumerate(self.img_list):
            res = registerCriminal(img, path, i + 1)
            if res is not None: no_face.append(res)

        if no_face:
            messagebox.showerror("Error", f"Faces not detected in some images: {no_face}")
            shutil.rmtree(path, ignore_errors=True)
            return

        # Save to DB
        entry_data = {
            "Name": data["Name"].lower(),
            "Father's Name": data["Father's Name"],
            "Gender": data["Gender"],
            "DOB(yyyy-mm-dd)": data["DOB (yyyy-mm-dd)"],
            "Crimes Done": data["Crimes"]
        }
        rowId = insertData(entry_data)
        
        if rowId >= 0:
            final_path = os.path.join('face_samples', entry_data["Name"])
            if os.path.exists(final_path): shutil.rmtree(final_path)
            shutil.move(path, final_path)
            
            # Save profile pic
            if not os.path.isdir("profile_pics"): os.mkdir("profile_pics")
            cv2.imwrite(f"profile_pics/criminal {rowId}.png", self.img_list[0])
            
            messagebox.showinfo("Success", "Criminal Registered Successfully!")
            self.show_dashboard()

    def show_live_surveillance(self):
        self.clear_main_frame()
        
        container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        container.pack(fill="both", expand=True)

        header_frame = ctk.CTkFrame(container, fg_color="transparent")
        header_frame.pack(fill="x", pady=10)
        
        header = ctk.CTkLabel(header_frame, text="LIVE SURVEILLANCE FEED", font=ctk.CTkFont(size=20, weight="bold"))
        header.pack(side="left", padx=20)
        
        self.status_indicator = ctk.CTkLabel(header_frame, text="● LIVE", text_color="red", font=ctk.CTkFont(size=14, weight="bold"))
        self.status_indicator.pack(side="left")

        feed_split = ctk.CTkFrame(container, fg_color="transparent")
        feed_split.pack(fill="both", expand=True, padx=20, pady=10)
        feed_split.grid_columnconfigure(0, weight=3)
        feed_split.grid_columnconfigure(1, weight=1)

        self.video_container = ctk.CTkFrame(feed_split, fg_color="black")
        self.video_container.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        self.img_label = ctk.CTkLabel(self.video_container, text="Initializing Camera...")
        self.img_label.pack(expand=True, fill="both")

        self.log_frame = ctk.CTkScrollableFrame(feed_split, label_text="Detected Criminals", label_font=ctk.CTkFont(weight="bold"))
        self.log_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        # Start Thread
        (model, names) = train_model()
        self.thread_event = threading.Event()
        self.thread = threading.Thread(target=self.webcam_loop, args=(model, names))
        self.thread.start()

    def webcam_loop(self, model, names):
        start_time = time.time()
        self.webcam = cv2.VideoCapture(0)
        old_recognized = []
        
        while not self.thread_event.is_set():
            ret, frame = self.webcam.read()
            if not ret: continue

            frame = cv2.flip(frame, 1)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = detect_faces(gray)
            frame, recognized = recognize_face(model, frame, gray, faces, names)

            # Temporal Smoothing
            if recognized:
                self.name_buffer.append(recognized[0][0])
            else:
                self.name_buffer.append(None)

            counts = collections.Counter(self.name_buffer)
            most_common, count = counts.most_common(1)[0]
            
            stable_recognized = []
            if most_common and count >= 6:
                stable_recognized = [most_common]

            if stable_recognized != old_recognized:
                # Update sidebar logs (UI safely)
                self.after(0, lambda r=stable_recognized: self.update_logs(r))
                old_recognized = stable_recognized

            # Update Video (UI safely)
            self.after(0, lambda f=frame: self.update_video(f))

    def update_video(self, frame):
        if self.img_label:
            img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(img)
            # Resize while maintaining aspect ratio or fit container
            img = ctk.CTkImage(light_image=img, dark_image=img, size=(800, 500))
            self.img_label.configure(image=img, text="")

    def update_logs(self, names):
        for widget in self.log_frame.winfo_children():
            widget.destroy()
        
        for name in names:
            btn = ctk.CTkButton(self.log_frame, text=f"⚠️ {name}", fg_color="#d35400", hover_color="#e67e22", 
                               command=lambda n=name: self.show_profile_popup(n))
            btn.pack(pady=5, fill="x")

    def show_profile_popup(self, name):
        id, data = retrieveData(name)
        if not data: return

        popup = ctk.CTkToplevel(self)
        popup.title(f"Criminal Profile - {name}")
        popup.geometry("600x400")
        popup.after(100, popup.lift)

        content = ctk.CTkFrame(popup)
        content.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Profile Pic
        pic_path = f"profile_pics/criminal {id}.png"
        if os.path.exists(pic_path):
            img = Image.open(pic_path)
            img = ctk.CTkImage(light_image=img, dark_image=img, size=(150, 150))
            lbl = ctk.CTkLabel(content, image=img, text="")
            lbl.pack(pady=10)

        for k, v in data.items():
            ctk.CTkLabel(content, text=f"{k}: {v}", font=ctk.CTkFont(size=14)).pack(pady=2, anchor="w")

    def show_video_analysis(self):
        self.clear_main_frame()
        # Similar to live surveillance but with file selection
        container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        container.pack(fill="both", expand=True)
        
        ctk.CTkLabel(container, text="Offline Video Analysis", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)
        
        btn = ctk.CTkButton(container, text="Choose Video File", command=self.handle_video_select)
        btn.pack(pady=40)

    def handle_video_select(self):
        filetype = [("Video", "*.mp4 *.mkv *.avi")]
        path = filedialog.askopenfilename(title="Select Video", filetypes=filetype)
        if path:
            self.show_live_surveillance() # Reusing the live view but with file source
            # Modify thread logic for file source...

if __name__ == "__main__":
    app = App()
    app.mainloop()
