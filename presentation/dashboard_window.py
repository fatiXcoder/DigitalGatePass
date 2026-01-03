import tkinter as tk
from presentation.visitor import VisitorWindow
from presentation.gatepass import GatePassWindow
from presentation.security_window import SecurityWindow

class DashboardWindow:
    def __init__(self, root, role):
        self.root = root
        self.root.title("Dashboard - Digital Gate Pass System")
        self.root.geometry("800x600")
        self.role = role
        
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#3b5998", height=100)
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text=f"Welcome, {self.role}", font=("Arial", 20, "bold"), fg="white", bg="#3b5998").pack(pady=30)

        # Content Frame
        content_frame = tk.Frame(self.root, pady=50)
        content_frame.pack()

        # Buttons Grid
        btn_font = ("Arial", 14, "bold")
        btn_width = 25

        # 1. Manage Visitors
        tk.Button(content_frame, text="Manage Visitors", command=self.open_visitor_window, 
                  bg="#2196f3", fg="white", width=btn_width, height=2).grid(row=0, column=0, padx=20, pady=20)

        # 2. Issue Gate Pass
        tk.Button(content_frame, text="Issue Gate Pass", command=self.open_gatepass_window, 
                  bg="#ff9800", fg="white", width=btn_width, height=2).grid(row=0, column=1, padx=20, pady=20)

        # 3. Security Check (Guard)
        tk.Button(content_frame, text="Security Check (Log)", command=self.open_security_window, 
                  bg="#f44336", fg="white", width=btn_width, height=2).grid(row=1, column=0, padx=20, pady=20)

        # 4. Logout
        tk.Button(content_frame, text="Logout", command=self.logout, 
                  bg="#607d8b", fg="white", width=btn_width, height=2).grid(row=1, column=1, padx=20, pady=20)

    def open_visitor_window(self):
        window = tk.Toplevel(self.root)
        VisitorWindow(window)

    def open_gatepass_window(self):
        window = tk.Toplevel(self.root)
        GatePassWindow(window)

    def open_security_window(self):
        window = tk.Toplevel(self.root)
        SecurityWindow(window)

    def logout(self):
        self.root.destroy()
        # In main.py, destroy triggers app termination effectively or return to login if wired
