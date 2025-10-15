import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class AdvancedBMICalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("🏥 Advanced BMI Calculator")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f2f5')
        
        # Modern color scheme
        self.colors = {
            'primary': '#3498db',
            'secondary': '#2c3e50',
            'accent': '#e74c3c',
            'success': '#27ae60',
            'warning': '#f39c12',
            'background': '#ecf0f1',
            'text': '#2c3e50',
            'card_bg': '#ffffff'
        }
        
        self.history_file = "bmi_history_gui.json"
        self.history = self.load_history()
        
        self.setup_styles()
        self.setup_ui()
    
    def setup_styles(self):
        """Configure modern styles"""
        style = ttk.Style()
        style.configure('Card.TFrame', background=self.colors['card_bg'])
        style.configure('Title.TLabel', background=self.colors['secondary'], 
                       foreground='white', font=('Arial', 14, 'bold'))
        style.configure('Primary.TButton', background=self.colors['primary'],
                       foreground='white', font=('Arial', 10, 'bold'))
    
    def load_history(self):
        """Load BMI history"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_history(self):
        """Save BMI history"""
        with open(self.history_file, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def setup_ui(self):
        """Create the user interface"""
        # Header
        header_frame = ttk.Frame(self.root, style='Title.TLabel', relief='raised', padding="20")
        header_frame.pack(fill='x', padx=10, pady=10)
        
        title_label = ttk.Label(header_frame, text="🏥 Advanced BMI Calculator", 
                               style='Title.TLabel', font=('Arial', 18, 'bold'))
        title_label.pack()
        
        subtitle_label = ttk.Label(header_frame, text="Track Your Health Journey with Professional Tools", 
                                  style='Title.TLabel', font=('Arial', 10))
        subtitle_label.pack()
        
        # Main content frame
        main_frame = ttk.Frame(self.root, style='Card.TFrame', padding="20")
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left side - Input and Results
        left_frame = ttk.Frame(main_frame, style='Card.TFrame')
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Right side - Chart
        right_frame = ttk.Frame(main_frame, style='Card.TFrame')
        right_frame.pack(side='right', fill='both', expand=True)
        
        self.setup_input_section(left_frame)
        self.setup_chart_section(right_frame)
        
        # History section at bottom
        self.setup_history_section()
    
    def setup_input_section(self, parent):
        """Setup input and results section"""
        # Input frame
        input_frame = ttk.LabelFrame(parent, text="BMI Calculation", padding="15")
        input_frame.pack(fill='x', pady=(0, 15))
        
        # Weight input
        ttk.Label(input_frame, text="Weight (kg):", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        self.weight_var = tk.DoubleVar()
        weight_entry = ttk.Entry(input_frame, textvariable=self.weight_var, font=('Arial', 11), width=15)
        weight_entry.grid(row=0, column=1, sticky='w', pady=5, padx=(10, 0))
        
        # Height input
        ttk.Label(input_frame, text="Height (cm):", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        self.height_var = tk.DoubleVar()
        height_entry = ttk.Entry(input_frame, textvariable=self.height_var, font=('Arial', 11), width=15)
        height_entry.grid(row=1, column=1, sticky='w', pady=5, padx=(10, 0))
        
        # Calculate button
        calc_btn = ttk.Button(input_frame, text="Calculate BMI", command=self.calculate_bmi,
                             style='Primary.TButton')
        calc_btn.grid(row=2, column=0, columnspan=2, pady=15)
        
        # Results frame
        results_frame = ttk.LabelFrame(parent, text="Results", padding="15")
        results_frame.pack(fill='x', pady=(0, 15))
        
        self.bmi_var = tk.StringVar(value="--")
        self.category_var = tk.StringVar(value="--")
        self.message_var = tk.StringVar(value="Enter your details and calculate")
        
        ttk.Label(results_frame, text="Your BMI:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w')
        bmi_value = ttk.Label(results_frame, textvariable=self.bmi_var, font=('Arial', 24, 'bold'),
                             foreground=self.colors['primary'])
        bmi_value.grid(row=0, column=1, sticky='w', padx=(10, 0))
        
        ttk.Label(results_frame, text="Category:", font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        category_label = ttk.Label(results_frame, textvariable=self.category_var, font=('Arial', 12, 'bold'))
        category_label.grid(row=1, column=1, sticky='w', padx=(10, 0), pady=5)
        
        message_label = ttk.Label(results_frame, textvariable=self.message_var, font=('Arial', 9),
                                foreground=self.colors['text'], wraplength=300)
        message_label.grid(row=2, column=0, columnspan=2, sticky='w', pady=10)
        
        # Save button
        save_btn = ttk.Button(results_frame, text="💾 Save to History", command=self.save_to_history,
                             style='Primary.TButton')
        save_btn.grid(row=3, column=0, columnspan=2, pady=10)
        
        # BMI Scale
        scale_frame = ttk.LabelFrame(parent, text="BMI Categories", padding="10")
        scale_frame.pack(fill='x')
        
        categories = [
            ("Underweight", "< 18.5", "#28a745"),
            ("Normal Weight", "18.5 - 24.9", "#17a2b8"),
            ("Overweight", "25 - 29.9", "#ffc107"),
            ("Obese", "≥ 30", "#dc3545")
        ]
        
        for i, (name, range_, color) in enumerate(categories):
            frame = ttk.Frame(scale_frame)
            frame.pack(fill='x', pady=2)
            
            color_label = ttk.Label(frame, background=color, width=3)
            color_label.pack(side='left', padx=(0, 10))
            
            ttk.Label(frame, text=name, font=('Arial', 9)).pack(side='left')
            ttk.Label(frame, text=range_, font=('Arial', 9, 'bold')).pack(side='right')
    
    def setup_chart_section(self, parent):
        """Setup the chart section"""
        chart_frame = ttk.LabelFrame(parent, text="BMI Trend Analysis", padding="10")
        chart_frame.pack(fill='both', expand=True)
        
        # Create matplotlib figure
        self.fig, self.ax = plt.subplots(figsize=(6, 4), facecolor='#f8f9fa')
        self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        self.update_chart()
    
    def setup_history_section(self):
        """Setup history display section"""
        history_frame = ttk.LabelFrame(self.root, text="BMI History", padding="15")
        history_frame.pack(fill='x', padx=10, pady=10)
        
        # Create treeview for history
        columns = ('Date', 'BMI', 'Category', 'Weight', 'Height')
        self.history_tree = ttk.Treeview(history_frame, columns=columns, show='headings', height=6)
        
        # Define headings
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=100)
        
        self.history_tree.pack(fill='x', pady=(0, 10))
        
        # History actions
        action_frame = ttk.Frame(history_frame)
        action_frame.pack(fill='x')
        
        ttk.Button(action_frame, text="🔄 Refresh", command=self.update_history_display).pack(side='left', padx=(0, 10))
        ttk.Button(action_frame, text="🗑️ Clear History", command=self.clear_history).pack(side='left', padx=(0, 10))
        ttk.Button(action_frame, text="📊 Export Data", command=self.export_data).pack(side='left')
    
    def calculate_bmi(self):
        """Calculate BMI and display results"""
        try:
            weight = self.weight_var.get()
            height = self.height_var.get() / 100  # Convert to meters
            
            if weight < 20 or weight > 300:
                messagebox.showerror("Error", "Weight must be between 20kg and 300kg")
                return
            
            if height < 1.0 or height > 2.5:
                messagebox.showerror("Error", "Height must be between 100cm and 250cm")
                return
            
            bmi = weight / (height ** 2)
            category, message = self.get_bmi_category(bmi)
            
            self.bmi_var.set(f"{bmi:.1f}")
            self.category_var.set(category)
            self.message_var.set(message)
            
            # Update category color
            self.update_category_color(category)
            
        except Exception as e:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def get_bmi_category(self, bmi):
        """Get BMI category and message"""
        if bmi < 18.5:
            return "Underweight", "Consider consulting a nutritionist for healthy weight gain"
        elif bmi < 25:
            return "Normal Weight", "Excellent! Maintain your healthy lifestyle"
        elif bmi < 30:
            return "Overweight", "Regular exercise and balanced diet recommended"
        else:
            return "Obese", "Consider consulting a healthcare provider"
    
    def update_category_color(self, category):
        """Update category label color based on BMI"""
        colors = {
            "Underweight": "#28a745",
            "Normal Weight": "#17a2b8", 
            "Overweight": "#ffc107",
            "Obese": "#dc3545"
        }
        # This would need additional implementation for color updates
    
    def save_to_history(self):
        """Save current BMI to history"""
        if self.bmi_var.get() == "--":
            messagebox.showwarning("Warning", "Please calculate BMI first")
            return
        
        entry = {
            'bmi': float(self.bmi_var.get()),
            'weight': self.weight_var.get(),
            'height': self.height_var.get() / 100,
            'category': self.category_var.get(),
            'date': datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        self.history.append(entry)
        self.save_history()
        self.update_history_display()
        self.update_chart()
        
        messagebox.showinfo("Success", "BMI saved to history!")
    
    def update_history_display(self):
        """Update the history treeview"""
        # Clear existing items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Add history items (newest first)
        for entry in reversed(self.history[-10:]):  # Show last 10 entries
            self.history_tree.insert('', 'end', values=(
                entry['date'],
                f"{entry['bmi']:.1f}",
                entry['category'],
                f"{entry['weight']:.1f}kg",
                f"{entry['height']*100:.0f}cm"
            ))
    
    def update_chart(self):
        """Update the BMI trend chart"""
        self.ax.clear()
        
        if len(self.history) > 1:
            dates = [i for i in range(len(self.history))]
            bmis = [entry['bmi'] for entry in self.history]
            
            self.ax.plot(dates, bmis, marker='o', linewidth=2, markersize=4, color=self.colors['primary'])
            self.ax.fill_between(dates, bmis, alpha=0.3, color=self.colors['primary'])
            
            # Add category zones
            self.ax.axhspan(0, 18.5, alpha=0.2, color='green', label='Underweight')
            self.ax.axhspan(18.5, 25, alpha=0.2, color='blue', label='Normal')
            self.ax.axhspan(25, 30, alpha=0.2, color='orange', label='Overweight')
            self.ax.axhspan(30, 40, alpha=0.2, color='red', label='Obese')
            
            self.ax.set_xlabel('Entries')
            self.ax.set_ylabel('BMI')
            self.ax.set_title('BMI Trend Over Time')
            self.ax.grid(True, alpha=0.3)
            self.ax.legend()
        
        else:
            self.ax.text(0.5, 0.5, 'Not enough data\nCalculate and save BMI entries', 
                        ha='center', va='center', transform=self.ax.transAxes, fontsize=12)
            self.ax.set_title('BMI Trend Over Time')
        
        self.canvas.draw()
    
    def clear_history(self):
        """Clear all history"""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all history?"):
            self.history = []
            self.save_history()
            self.update_history_display()
            self.update_chart()
            messagebox.showinfo("Success", "History cleared!")
    
    def export_data(self):
        """Export data to CSV"""
        try:
            import csv
            filename = f"bmi_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Date', 'BMI', 'Category', 'Weight (kg)', 'Height (cm)'])
                
                for entry in self.history:
                    writer.writerow([
                        entry['date'],
                        entry['bmi'],
                        entry['category'],
                        entry['weight'],
                        entry['height'] * 100
                    ])
            
            messagebox.showinfo("Success", f"Data exported to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not export data: {str(e)}")

def main():
    root = tk.Tk()
    app = AdvancedBMICalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()