import tkinter as tk
from tkinter import ttk, messagebox

class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book Application")
        self.root.geometry("750x550")
        self.root.resizable(False, False)

        # List to store contact dictionaries
        self.contacts = []
        
        # Variable to track which contact is selected
        self.selected_item = None

        # --- GUI Styling ---
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", rowheight=25, font=('Arial', 10))
        style.configure("Treeview.Heading", font=('Arial', 11, 'bold'))

        # --- 1. Input Form Area (Top) ---
        self.frame_form = tk.LabelFrame(root, text="Contact Details", font=('Arial', 12, 'bold'), padx=10, pady=10)
        self.frame_form.pack(padx=10, pady=10, fill="x")

        # Grid layout for labels and entries
        tk.Label(self.frame_form, text="Name:").grid(row=0, column=0, padx=5, sticky="e")
        self.entry_name = ttk.Entry(self.frame_form, width=25)
        self.entry_name.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.frame_form, text="Phone No:").grid(row=0, column=2, padx=5, sticky="e")
        self.entry_phone = ttk.Entry(self.frame_form, width=25)
        self.entry_phone.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(self.frame_form, text="Email:").grid(row=1, column=0, padx=5, sticky="e")
        self.entry_email = ttk.Entry(self.frame_form, width=25)
        self.entry_email.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(self.frame_form, text="Address:").grid(row=1, column=2, padx=5, sticky="e")
        self.entry_address = ttk.Entry(self.frame_form, width=25)
        self.entry_address.grid(row=1, column=3, padx=5, pady=5)

        # --- 2. Button Area (Middle) ---
        self.frame_buttons = tk.Frame(root)
        self.frame_buttons.pack(pady=5)

        self.btn_add = ttk.Button(self.frame_buttons, text="Add Contact", command=self.add_contact)
        self.btn_add.grid(row=0, column=0, padx=5)

        self.btn_update = ttk.Button(self.frame_buttons, text="Update Contact", command=self.update_contact, state="disabled")
        self.btn_update.grid(row=0, column=1, padx=5)

        self.btn_delete = ttk.Button(self.frame_buttons, text="Delete Contact", command=self.delete_contact, state="disabled")
        self.btn_delete.grid(row=0, column=2, padx=5)

        self.btn_clear = ttk.Button(self.frame_buttons, text="Clear Fields", command=self.clear_fields)
        self.btn_clear.grid(row=0, column=3, padx=5)

        # --- 3. Search Area (Middle-Low) ---
        self.frame_search = tk.Frame(root)
        self.frame_search.pack(pady=5, fill="x", padx=10)
        
        tk.Label(self.frame_search, text="Search:").pack(side="left", padx=5)
        self.entry_search = ttk.Entry(self.frame_search, width=40)
        self.entry_search.pack(side="left", padx=5)
        self.entry_search.bind('<KeyRelease>', self.search_contact)

        # --- 4. List Display Area (Bottom) ---
        self.frame_list = tk.Frame(root)
        self.frame_list.pack(padx=10, pady=10, fill="both", expand=True)

        # Treeview
        self.tree = ttk.Treeview(self.frame_list, columns=("ID", "Name", "Phone"), show='headings', selectmode="browse")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone Number")
        
        self.tree.column("ID", width=30, anchor="center")
        self.tree.column("Name", width=250)
        self.tree.column("Phone", width=250)
        
        self.tree.pack(side="left", fill="both", expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.frame_list, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    # --- Functions ---

    def add_contact(self):
        """Add a new contact."""
        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()
        address = self.entry_address.get().strip()

        if not name or not phone:
            messagebox.showwarning("Input Error", "Name and Phone Number are required!")
            return

        # Check for duplicates
        for contact in self.contacts:
            if contact['phone'] == phone:
                messagebox.showerror("Error", "A contact with this phone number already exists.")
                return

        contact = {
            "id": len(self.contacts) + 1, # Simple ID generation
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        self.contacts.append(contact)
        self.refresh_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact added successfully!")

    def refresh_list(self, data=None):
        """Refresh the Treeview."""
        # Clear current list
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Populate list
        contacts_to_show = data if data is not None else self.contacts
        
        for contact in contacts_to_show:
            self.tree.insert("", "end", values=(contact['id'], contact['name'], contact['phone']))

    def clear_fields(self):
        """Clear inputs and reset state."""
        self.entry_name.delete(0, tk.END)
        self.entry_phone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_address.delete(0, tk.END)
        self.entry_search.delete(0, tk.END)
        
        self.selected_item = None
        self.btn_add.config(state="normal")
        self.btn_update.config(state="disabled")
        self.btn_delete.config(state="disabled")
        
        # Only refresh if we are not in the middle of a search operation
        # (optional, but keeps list stable when clearing fields manually)
        # self.refresh_list() 

    def on_select(self, event):
        """Handle clicking a row."""
        selected = self.tree.selection()
        if selected:
            self.selected_item = selected[0]
            values = self.tree.item(self.selected_item)['values']
            selected_id = values[0]
            
            # Find contact
            contact = next((c for c in self.contacts if c['id'] == selected_id), None)

            if contact:
                self.entry_name.delete(0, tk.END)
                self.entry_name.insert(0, contact['name'])
                self.entry_phone.delete(0, tk.END)
                self.entry_phone.insert(0, contact['phone'])
                self.entry_email.delete(0, tk.END)
                self.entry_email.insert(0, contact['email'])
                self.entry_address.delete(0, tk.END)
                self.entry_address.insert(0, contact['address'])

                # Update buttons
                self.btn_add.config(state="disabled")
                self.btn_update.config(state="normal")
                self.btn_delete.config(state="normal")

    def update_contact(self):
        """Update selected contact."""
        if not self.selected_item:
            return

        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()
        address = self.entry_address.get().strip()

        if not name or not phone:
            messagebox.showwarning("Input Error", "Name and Phone Number are required!")
            return

        # Find the contact in the list
        current_values = self.tree.item(self.selected_item)['values']
        current_id = current_values[0]
        
        for idx, contact in enumerate(self.contacts):
            if contact['id'] == current_id:
                self.contacts[idx] = {
                    "id": contact['id'], # Keep same ID
                    "name": name,
                    "phone": phone,
                    "email": email,
                    "address": address
                }
                break
        
        self.refresh_list()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact updated successfully!")

    def delete_contact(self):
        """Delete the selected contact and remove from list."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a contact to delete.")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this contact?")
        if confirm:
            item = self.tree.item(selected[0])
            values = item['values']
            contact_id = values[0]
            
            # 1. Remove from data list
            self.contacts = [c for c in self.contacts if c['id'] != contact_id]
            
            # 2. Remove from visual list immediately
            self.tree.delete(selected[0])
            
            # 3. Reset UI
            self.clear_fields()
            messagebox.showinfo("Success", "Contact deleted successfully.")

    def search_contact(self, event=None):
        """Search by name or phone."""
        search_term = self.entry_search.get().lower().strip()
        
        if not search_term:
            self.refresh_list() # Show all
            return

        filtered_data = []
        for contact in self.contacts:
            if (search_term in contact['name'].lower()) or (search_term in contact['phone'].lower()):
                filtered_data.append(contact)
        
        self.refresh_list(filtered_data)

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()