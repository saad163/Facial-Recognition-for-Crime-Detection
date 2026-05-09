import customtkinter as ctk
from tkinter import messagebox
import os
import subprocess

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class LoginApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sentinel - Secure Login")
        self.geometry("400x500")
        self.resizable(False, False)

        # Center frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.8, relheight=0.8)

        self.title_label = ctk.CTkLabel(self.main_frame, text="SENTINEL", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=(30, 10))

        self.subtitle_label = ctk.CTkLabel(self.main_frame, text="Security Access Control", font=ctk.CTkFont(size=12))
        self.subtitle_label.pack(pady=(0, 30))

        # Username
        self.username_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Username", height=40)
        self.username_entry.pack(pady=10, padx=30, fill="x")

        # Password
        self.password_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Password", show="*", height=40)
        self.password_entry.pack(pady=10, padx=30, fill="x")

        # Buttons
        self.login_button = ctk.CTkButton(self.main_frame, text="Login", command=self.login_verify, height=40, font=ctk.CTkFont(weight="bold"))
        self.login_button.pack(pady=(30, 10), padx=30, fill="x")

        self.register_button = ctk.CTkButton(self.main_frame, text="Register New Account", command=self.register_user, fg_color="transparent", border_width=1)
        self.register_button.pack(pady=10, padx=30, fill="x")

    def login_verify(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if os.path.exists(username):
            with open(username, "r") as f:
                lines = f.read().splitlines()
                if password in lines:
                    messagebox.showinfo("Access Granted", f"Welcome back, {username}")
                    self.destroy()
                    # Launch modern dashboard
                    subprocess.Popen(["python", "modern_home.py"])
                    return
        
        messagebox.showerror("Access Denied", "Invalid username or password")

    def register_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        if os.path.exists(username):
            messagebox.showerror("Error", "User already exists")
            return

        with open(username, "w") as f:
            f.write(f"{username}\n{password}")
        
        messagebox.showinfo("Success", "Account created successfully. You can now login.")

if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()
