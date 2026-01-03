import tkinter as tk
from tkinter import messagebox
from data_access.user_model import UserModel

class LoginWindow:
    def __init__(self, root, on_login_success):
        self.root = root
        self.root.title("Login - Digital Gate Pass System")
        self.root.geometry("400x350")
        self.root.configure(bg="#f0f2f5")
        
        self.on_login_success = on_login_success
        self.user_model = UserModel()

        # Styles
        self.label_font = ("Arial", 12)
        self.entry_font = ("Arial", 12)
        
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#3b5998", height=80)
        header_frame.pack(fill=tk.X)
        header_label = tk.Label(header_frame, text="Security Login", font=("Arial", 20, "bold"), fg="white", bg="#3b5998")
        header_label.pack(pady=20)

        # Login Frame
        form_frame = tk.Frame(self.root, bg="#f0f2f5", padx=40, pady=20)
        form_frame.pack(fill=tk.BOTH, expand=True)

        # Username
        tk.Label(form_frame, text="Username", font=self.label_font, bg="#f0f2f5").pack(anchor="w", pady=(10, 5))
        self.username_entry = tk.Entry(form_frame, font=self.entry_font)
        self.username_entry.pack(fill=tk.X, pady=5)

        # Password
        tk.Label(form_frame, text="Password", font=self.label_font, bg="#f0f2f5").pack(anchor="w", pady=(10, 5))
        self.password_entry = tk.Entry(form_frame, font=self.entry_font, show="*")
        self.password_entry.pack(fill=tk.X, pady=5)

        # Login Button
        login_btn = tk.Button(form_frame, text="Login", command=self.handle_login, font=("Arial", 12, "bold"), bg="#3b5998", fg="white", cursor="hand2")
        login_btn.pack(fill=tk.X, pady=20)

    def handle_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Validation Error", "Please enter both username and password.")
            return

        role = self.user_model.authenticate_user(username, password)
        
        if role:
            # messagebox.showinfo("Success", f"Welcome, {role}!") # Optional
            self.on_login_success(role)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")


