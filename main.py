import tkinter as tk
from presentation.login import LoginWindow
from presentation.dashboard_window import DashboardWindow

class MainApplication:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw() # Hide root initially for clean switching
        
        self.show_login()
        
    def show_login(self):
        login_root = tk.Toplevel(self.root)
        # Handle close event
        login_root.protocol("WM_DELETE_WINDOW", self.root.quit)
        self.login_window = LoginWindow(login_root, self.on_login_success)
        
    def on_login_success(self, role):
        # Close login window
        self.login_window.root.destroy()
        
        # Open Dashboard
        self.show_dashboard(role)
        
    def show_dashboard(self, role):
        dashboard_root = tk.Toplevel(self.root)
        dashboard_root.protocol("WM_DELETE_WINDOW", self.root.quit)
        self.dashboard = DashboardWindow(dashboard_root, role)
        
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = MainApplication()
    app.run()
