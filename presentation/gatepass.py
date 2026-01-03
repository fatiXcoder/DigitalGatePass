import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry  # Requires pip install tkcalendar, fallback to Entry if not allowed
from data_access.visitor_model import VisitorModel
from data_access.gatepass_model import GatePassModel
from datetime import datetime

class GatePassWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Issue Gate Pass - Digital Gate Pass System")
        self.root.geometry("600x500")
        
        self.visitor_model = VisitorModel()
        self.gatepass_model = GatePassModel()
        
        self.selected_visitor_id = None
        
        self.create_widgets()
        self.load_visitors()

    def create_widgets(self):
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        tk.Label(main_frame, text="Generate New Gate Pass", font=("Arial", 16, "bold")).pack(pady=(0, 20))

        # Select Visitor
        tk.Label(main_frame, text="Select Visitor:").pack(anchor="w")
        self.visitor_combo = ttk.Combobox(main_frame, state="readonly")
        self.visitor_combo.pack(fill=tk.X, pady=5)
        self.visitor_combo.bind("<<ComboboxSelected>>", self.on_visitor_select)



        # Expiry Date
        tk.Label(main_frame, text="Expiry Date (YYYY-MM-DD):").pack(anchor="w", pady=(10, 0))
        # Using Entry for simplicity since we don't know if tkcalendar is installed
        self.expiry_entry = tk.Entry(main_frame) 
        self.expiry_entry.insert(0, datetime.now().strftime("%Y-%m-%d 23:59:59"))
        self.expiry_entry.pack(fill=tk.X, pady=5)

        # Submit Button
        tk.Button(main_frame, text="Issue Gate Pass", command=self.submit_pass, bg="#2196f3", fg="white", font=("Arial", 11, "bold")).pack(fill=tk.X, pady=30)
        
        # Status Label
        self.status_lbl = tk.Label(main_frame, text="", fg="green")
        self.status_lbl.pack()

    def load_visitors(self):
        self.visitors = self.visitor_model.get_all_visitors()
        # visitor list is tuples: (ID, Name, ...)
        # We want to display Name (ID)
        self.visitor_map = {f"{v[1]} (ID: {v[0]})": v[0] for v in self.visitors}
        self.visitor_combo['values'] = list(self.visitor_map.keys())

    def on_visitor_select(self, event):
        selection = self.visitor_combo.get()
        self.selected_visitor_id = self.visitor_map.get(selection)

    def submit_pass(self):
        if not self.selected_visitor_id:
            messagebox.showwarning("Validation", "Please select a visitor.")
            return
            
        expiry = self.expiry_entry.get()
        
        if not expiry:
            messagebox.showwarning("Validation", "Expiry Date is required.")
            return
            
        success = self.gatepass_model.issue_gatepass(
            visitor_id=self.selected_visitor_id,
            expiry_time=expiry
        )
        
        if success:
            messagebox.showinfo("Success", "Gate Pass Issued Successfully!")
            self.status_lbl.config(text=f"Pass issued for Visitor ID {self.selected_visitor_id}")
            self.root.destroy()
        else:
            messagebox.showerror("Error", "Failed to issue gate pass.")

if __name__ == "__main__":
    root = tk.Tk()
    app = GatePassWindow(root)
    root.mainloop()
