import tkinter as tk
from tkinter import ttk, messagebox

# --- UML Diagram Implementation ---

class Vehicle:
    def __init__(self, vehicle_id: int, brand: str):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.is_available = True

    def rent_vehicle(self) -> bool:
        if self.is_available:
            self.is_available = False
            return True
        return False

    def return_vehicle(self) -> bool:
        if not self.is_available:
            self.is_available = True
            return True
        return False

    def calculate_rental_cost(self, hours: float) -> float:
        # To be overridden by child classes
        return 0.0


class Car(Vehicle):
    def __init__(self, vehicle_id: int, brand: str, doors: int):
        super().__init__(vehicle_id, brand)
        self.doors = doors

    def calculate_rental_cost(self, hours: float) -> float:
        # Example flat rate for Car: $20 per hour
        return 20.0 * hours


class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id: int, brand: str, battery_level: float):
        super().__init__(vehicle_id, brand)
        self.battery_level = battery_level

    def calculate_rental_cost(self, hours: float) -> float:
        # Example flat rate for Electric Scooter: $5 per hour
        return 5.0 * hours


# --- GUI Implementation ---

class VehicleRentalApp:
    def __init__(self, root, vehicles):
        self.root = root
        self.root.title("Vehicle Rental System")
        self.root.geometry("750x450")
        self.root.configure(bg="#2b2b2b")
        
        self.vehicles = vehicles
        
        self.setup_styles()
        self.create_widgets()
        self.refresh_tree()
        
    def setup_styles(self):
        self.style = ttk.Style()
        available_themes = self.style.theme_names()
        if 'clam' in available_themes:
            self.style.theme_use('clam')
            
    
        bg_color = "#2b2b2b"
        fg_color = "#ffffff"
        accent_color = "#4a90e2"
        
        self.style.configure("TFrame", background=bg_color)
        self.style.configure("TLabel", background=bg_color, foreground=fg_color, font=("Segoe UI", 12))
        
        self.style.configure(
            "TButton",
            font=("Segoe UI", 11, "bold"),
            padding=8,
            background=accent_color,
            foreground="white",
            borderwidth=0
        )
        self.style.map("TButton", background=[("active", "#357ABD")])
        
        self.style.configure(
            "Treeview",
            font=("Segoe UI", 11),
            rowheight=30,
            background="#3c3f41",
            foreground="white",
            fieldbackground="#3c3f41",
            borderwidth=0
        )
        self.style.map("Treeview", background=[('selected', '#4a90e2')])
        self.style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 12, "bold"),
            background="#1e1e1e",
            foreground="white",
            borderwidth=0
        )

    def create_widgets(self):
        header_frame = tk.Frame(self.root, bg="#1e1e1e", pady=15)
        header_frame.pack(fill=tk.X)
        
        header_lbl = tk.Label(
            header_frame, 
            text="🚗 Vehicle Rental System", 
            font=("Segoe UI", 24, "bold"), 
            bg="#1e1e1e", 
            fg="#ffffff"
        )
        header_lbl.pack()

        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=20)
        
        columns = ("id", "type", "brand", "details", "status")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=8)
        
        self.tree.heading("id", text="ID")
        self.tree.heading("type", text="Type")
        self.tree.heading("brand", text="Brand")
        self.tree.heading("details", text="Details")
        self.tree.heading("status", text="Status")
        
        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("type", width=130, anchor=tk.CENTER)
        self.tree.column("brand", width=180, anchor=tk.W)
        self.tree.column("details", width=140, anchor=tk.CENTER)
        self.tree.column("status", width=100, anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        control_frame = ttk.Frame(self.root)
        control_frame.pack(fill=tk.X, padx=25, pady=(0, 25))
        
        # Entry for Rental Duration (Hours)
        hours_lbl = ttk.Label(control_frame, text="Hours for Return:")
        hours_lbl.pack(side=tk.LEFT, padx=(0, 10))
        
        self.hours_var = tk.StringVar(value="1")
        self.hours_spinbox = ttk.Spinbox(
            control_frame, 
            from_=1, to=1000, 
            textvariable=self.hours_var, 
            width=5, 
            font=("Segoe UI", 12)
        )
        self.hours_spinbox.pack(side=tk.LEFT, padx=(0, 25))
        
        self.btn_rent = ttk.Button(control_frame, text="✅ Rent Selected", command=self.rent_selected)
        self.btn_rent.pack(side=tk.LEFT, padx=5)
        
        self.btn_return = ttk.Button(control_frame, text="🔙 Return Selected", command=self.return_selected)
        self.btn_return.pack(side=tk.LEFT, padx=5)

    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        for v in self.vehicles:
            v_type = "Car" if isinstance(v, Car) else "Electric Scooter"
            details = f"{v.doors} doors" if isinstance(v, Car) else f"{v.battery_level}% battery"
            status = "Available" if v.is_available else "Rented ⏳"
            
            self.tree.insert("", tk.END, values=(v.vehicle_id, v_type, v.brand, details, status))

    def get_selected_vehicle(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a vehicle from the list first.")
            return None
        
        item = self.tree.item(selected[0])
        vehicle_id = item['values'][0]
        
        for v in self.vehicles:
            if v.vehicle_id == vehicle_id:
                return v
        return None

    def rent_selected(self):
        v = self.get_selected_vehicle()
        if not v:
            return
            
        if not v.is_available:
            messagebox.showwarning("Action Invalid", f"The {v.brand} is already rented out.")
            return
            
        if v.rent_vehicle():
            messagebox.showinfo("Success", f"Successfully rented: {v.brand}!")
            self.refresh_tree()

    def return_selected(self):
        v = self.get_selected_vehicle()
        if not v:
            return
            
        if v.is_available:
            messagebox.showinfo("Action Invalid", f"The {v.brand} is already in the lot (not rented).")
            return
            
        try:
            hours = float(self.hours_var.get())
            if hours <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number of hours (> 0).")
            return
            
        if v.return_vehicle():
            cost = v.calculate_rental_cost(hours)
            messagebox.showinfo(
                "Return Summary", 
                f"Successfully returned: {v.brand}\n"
                f"Duration: {hours} hours\n"
                f"Total Cost: ${cost:.2f}"
            )
            self.refresh_tree()

def main():
    # Instantiate the initial vehicle fleet
    fleet = [
        Car(101, "Tesla Model 3", 4),
        Car(102, "Ford Mustang", 2),
        Car(103, "Toyota Sienna", 4),
        Car(104, "Honda Civic", 4),
        Car(105, "Chevrolet Bolt", 4),
        ElectricScooter(201, "Segway Ninebot Max", 100.0),
        ElectricScooter(202, "Xiaomi Mi Pro 2", 80.5),
        ElectricScooter(203, "Razor EcoSmart", 45.0),
        ElectricScooter(204, "Glion Dolly", 60.0)
        # you can add more vehicles incase you want to test with a larger fleet
    ]
    
    # Runs the GUI
    root = tk.Tk()
    app = VehicleRentalApp(root, fleet)
    root.mainloop()

if __name__ == "__main__":
    main()
