import tkinter as tk
from tkinter import ttk, messagebox
from data_access.security_model import SecurityModel

class SecurityWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Security Check - Digital Gate Pass System")
        self.root.geometry("800x600")
        
        self.security_model = SecurityModel()
        
        self.create_widgets()
        self.load_history()

    def create_widgets(self):
        # --- Top Frame: Action ---
        action_frame = tk.LabelFrame(self.root, text="Check-In / Check-Out", padx=20, pady=20)
        action_frame.pack(fill=tk.X, padx=20, pady=20)

        tk.Label(action_frame, text="Enter Gate Pass ID:").pack(side=tk.LEFT, padx=5)
        
        self.pass_id_entry = tk.Entry(action_frame, font=("Arial", 12))
        self.pass_id_entry.pack(side=tk.LEFT, padx=10)
        self.pass_id_entry.bind('<Return>', lambda event: self.check_in()) # Enter key

        btn_in = tk.Button(action_frame, text="CHECK IN (Entry)", command=self.check_in, bg="#4caf50", fg="white", font=("Arial", 10, "bold"))
        btn_in.pack(side=tk.LEFT, padx=10)

        btn_out = tk.Button(action_frame, text="CHECK OUT (Exit)", command=self.check_out, bg="#f44336", fg="white", font=("Arial", 10, "bold"))
        btn_out.pack(side=tk.LEFT, padx=10)

        self.status_lbl = tk.Label(action_frame, text="Ready", fg="blue")
        self.status_lbl.pack(side=tk.LEFT, padx=20)

        # --- Bottom Frame: History ---
        history_frame = tk.LabelFrame(self.root, text="Recent Activity Log", padx=20, pady=10)
        history_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        columns = ("LogID", "PassID", "Visitor Name", "Entry Time", "Exit Time")
        self.tree = ttk.Treeview(history_frame, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
            
        self.tree.pack(fill=tk.BOTH, expand=True)

    def load_history(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        logs = self.security_model.get_recent_logs()
        for log in logs:
            # log format: (LogID, PassID, Name, Entry, Exit)
            self.tree.insert("", tk.END, values=list(log))

    def check_in(self):
        pid = self.pass_id_entry.get().strip()
        if not pid:
            messagebox.showwarning("Warning", "Please enter Gate Pass ID.")
            return
            
        success, msg = self.security_model.check_in(pid)
        self.handle_result(success, msg)

    def check_out(self):
        pid = self.pass_id_entry.get().strip()
        if not pid:
            messagebox.showwarning("Warning", "Please enter Gate Pass ID.")
            return
            
        success, msg = self.security_model.check_out(pid)
        self.handle_result(success, msg)

    def handle_result(self, success, msg):
        self.status_lbl.config(text=msg, fg="green" if success else "red")
        if success:
            self.pass_id_entry.delete(0, tk.END)
            self.load_history()
        else:
            messagebox.showerror("Error", msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = SecurityWindow(root)
    root.mainloop()
