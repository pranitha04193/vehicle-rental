import tkinter as tk
from tkinter import messagebox, ttk

class RentalGUI(tk.Tk):
    def __init__(self, shop):
        super().__init__()
        self.title("Vehicle Rental System")
        self.shop = shop
        self.create_widgets()

    def create_widgets(self):
        self.style = ttk.Style(self)
        self.style.theme_use('clam')

        # Custom styles for colors
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabelFrame', background='#e0e0e0', borderwidth=2, relief='solid')
        self.style.configure('TLabel', background='#e0e0e0', font=('Arial', 10, 'bold'))
        self.style.configure('TButton', background='#4CAF50', foreground='white', font=('Arial', 10, 'bold'))
        self.style.map('TButton', background=[('active', '#45a049')])
        self.style.configure('TEntry', fieldbackground='white')

        # Custom styles for sections
        self.style.configure('Rent.TLabelframe', background='#cce7ff')
        self.style.configure('Rent.TLabel', background='#cce7ff')
        self.style.configure('History.TLabelframe', background='#d4edda')
        self.style.configure('History.TLabel', background='#d4edda')
        self.style.configure('History.TButton', background='#28a745', foreground='white')
        self.style.map('History.TButton', background=[('active', '#218838')])

        # Main frame
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Rent section
        rent_labelframe = ttk.LabelFrame(main_frame, text="Rent a Vehicle", padding="10", style='Rent.TLabelframe')
        rent_labelframe.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)

        ttk.Label(rent_labelframe, text="Available Vehicles:", style='Rent.TLabel').grid(row=0, column=0, columnspan=2, sticky=tk.W)
        self.vehicle_listbox = tk.Listbox(rent_labelframe, height=10, bg='#ffffff', fg='#000000', selectbackground='#007bff', selectforeground='white')
        self.vehicle_listbox.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar = tk.Scrollbar(rent_labelframe, orient=tk.VERTICAL, command=self.vehicle_listbox.yview)
        self.vehicle_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        self.update_vehicle_list()
        ttk.Label(rent_labelframe, text="Days:", style='Rent.TLabel').grid(row=2, column=0, sticky=tk.W)
        self.days_entry = ttk.Entry(rent_labelframe)
        self.days_entry.grid(row=2, column=1, sticky=(tk.W, tk.E))
        ttk.Button(rent_labelframe, text="Rent Vehicle", command=self.rent_vehicle).grid(row=3, column=0, columnspan=2, pady=5)

        # History section
        history_labelframe = ttk.LabelFrame(main_frame, text="Rental History", padding="10", style='History.TLabelframe')
        history_labelframe.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)

        ttk.Button(history_labelframe, text="View Rental History", style='History.TButton', command=self.view_history).grid(row=0, column=0, pady=5)
        self.history_text = tk.Text(history_labelframe, height=10, width=50, bg='#ffffff', fg='#000000')
        self.history_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Exit
        ttk.Button(main_frame, text="Exit", command=self.quit).grid(row=2, column=0, pady=10)

        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        rent_labelframe.columnconfigure(0, weight=1)
        rent_labelframe.columnconfigure(1, weight=1)
        rent_labelframe.rowconfigure(1, weight=1)
        history_labelframe.columnconfigure(0, weight=1)
        history_labelframe.rowconfigure(1, weight=1)

    def update_vehicle_list(self):
        self.vehicle_listbox.delete(0, tk.END)
        available = self.shop.get_available_vehicles()
        for v in available:
            self.vehicle_listbox.insert(tk.END, str(v))

    def rent_vehicle(self):
        try:
            idx = self.vehicle_listbox.curselection()[0]
            days = int(self.days_entry.get())
            cost, model = self.shop.rent_vehicle(idx, days)
            messagebox.showinfo("Success", f"You rented the {model} for {days} days.\nTotal: ₹{cost}")
            self.update_vehicle_list()
            self.days_entry.delete(0, tk.END)
        except (ValueError, IndexError, tk.TclError) as e:
            messagebox.showerror("Error", f"Invalid input: {e}")

    def view_history(self):
        self.history_text.delete(1.0, tk.END)
        if not self.shop.rental_history:
            self.history_text.insert(tk.END, "No history recorded yet.")
        else:
            for entry in self.shop.rental_history:
                self.history_text.insert(tk.END, f"{entry['date']} | {entry['model']} | {entry['days']} days | Total: ₹{entry['cost']}\n")