import tkinter as tk
from tkinter import ttk, messagebox
from data_access.visitor_model import VisitorModel

class VisitorWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Visitor Management - Digital Gate Pass System")
        self.root.geometry("900x600")
        
        self.visitor_model = VisitorModel()
        
        self.create_widgets()
        self.load_visitors()

    def create_widgets(self):
        # --- Form Frame (Left Side) ---
        form_frame = tk.LabelFrame(self.root, text="Add New Visitor", padx=20, pady=20)
        form_frame.place(x=20, y=20, width=350, height=550)

        # Full Name
        tk.Label(form_frame, text="Full Name").pack(anchor="w", pady=5)
        self.name_entry = tk.Entry(form_frame)
        self.name_entry.pack(fill=tk.X)

        # Contact
        tk.Label(form_frame, text="Contact Number").pack(anchor="w", pady=5)
        self.contact_entry = tk.Entry(form_frame)
        self.contact_entry.pack(fill=tk.X)

        # CNIC
        tk.Label(form_frame, text="CNIC/ID").pack(anchor="w", pady=5)
        self.cnic_entry = tk.Entry(form_frame)
        self.cnic_entry.pack(fill=tk.X)


        # Purpose
        tk.Label(form_frame, text="Purpose").pack(anchor="w", pady=5)
        self.purpose_entry = tk.Entry(form_frame)
        self.purpose_entry.pack(fill=tk.X)

        # Buttons
        btn_frame = tk.Frame(form_frame, pady=20)
        btn_frame.pack(fill=tk.X)
        
        tk.Button(btn_frame, text="Add Visitor", command=self.add_visitor, bg="#4caf50", fg="white").pack(fill=tk.X, pady=5)
        tk.Button(btn_frame, text="Clear Form", command=self.clear_form).pack(fill=tk.X, pady=5)

        # --- List Frame (Right Side) ---
        list_frame = tk.LabelFrame(self.root, text="Visitor List", padx=20, pady=20)
        list_frame.place(x=390, y=20, width=490, height=550)

        # TreeView
        columns = ("ID", "Name", "Contact", "CNIC", "Purpose")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=80)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Delete Button
        tk.Button(list_frame, text="Delete Selected", command=self.delete_visitor, bg="#f44336", fg="white").pack(fill=tk.X, pady=10)

    def load_visitors(self):
        # Clear current list
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Fetch from DB
        visitors = self.visitor_model.get_all_visitors()
        for v in visitors:
            self.tree.insert("", tk.END, values=list(v))

    def add_visitor(self):
        name = self.name_entry.get()
        contact = self.contact_entry.get()
        cnic = self.cnic_entry.get()
        purpose = self.purpose_entry.get()
        
        if not name or not cnic:
            messagebox.showwarning("Validation", "Name and CNIC are required.")
            return

        conn_success = self.visitor_model.add_visitor(name, contact, cnic, purpose)
        if conn_success:
            messagebox.showinfo("Success", "Visitor added successfully.")
            self.clear_form()
            self.load_visitors()
        else:
            messagebox.showerror("Error", "Failed to add visitor.")

    def delete_visitor(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection", "Please select a visitor to delete.")
            return

        # Get Visitor ID (first column)
        item = self.tree.item(selected_item)
        visitor_id = item['values'][0]
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this visitor?"):
            success = self.visitor_model.delete_visitor(visitor_id)
            if success:
                self.load_visitors()
            else:
                messagebox.showerror("Error", "Failed to delete visitor.")

    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.cnic_entry.delete(0, tk.END)

        self.purpose_entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = VisitorWindow(root)
    root.mainloop()
