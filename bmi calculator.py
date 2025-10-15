import json
import os
from datetime import datetime

class SimpleBMICalculator:
    def __init__(self):
        self.history_file = "bmi_history.json"
        self.history = self.load_history()
    
    def load_history(self):
        """Load BMI history from JSON file"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_history(self):
        """Save BMI history to JSON file"""
        with open(self.history_file, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def calculate_bmi(self, weight, height):
        """Calculate BMI and return category"""
        bmi = weight / (height ** 2)
        return bmi, self.get_category(bmi)
    
    def get_category(self, bmi):
        """Get BMI category and health message"""
        if bmi < 18.5:
            return "Underweight", "Consider consulting a nutritionist"
        elif bmi < 25:
            return "Normal Weight", "Maintain your healthy lifestyle!"
        elif bmi < 30:
            return "Overweight", "Regular exercise can help"
        else:
            return "Obese", "Consider consulting a healthcare provider"
    
    def display_history(self):
        """Display BMI history"""
        if not self.history:
            print("\nNo history found.")
            return
        
        print("\n📊 BMI History:")
        print("-" * 60)
        for entry in self.history[-5:]:  # Show last 5 entries
            print(f"Date: {entry['date']}")
            print(f"BMI: {entry['bmi']:.1f} ({entry['category']})")
            print(f"Weight: {entry['weight']}kg, Height: {entry['height']*100:.0f}cm")
            print("-" * 60)
    
    def run(self):
        """Main program loop"""
        print("🏥 BMI Calculator - Command Line Version")
        print("=" * 40)
        
        while True:
            print("\nOptions:")
            print("1. Calculate BMI")
            print("2. View History")
            print("3. Clear History")
            print("4. Exit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                self.calculate_new_bmi()
            elif choice == '2':
                self.display_history()
            elif choice == '3':
                self.clear_history()
            elif choice == '4':
                print("Thank you for using BMI Calculator!")
                break
            else:
                print("Invalid choice. Please try again.")
    
    def calculate_new_bmi(self):
        """Calculate new BMI entry"""
        try:
            print("\nEnter your details:")
            weight = float(input("Weight (kg): "))
            height = float(input("Height (cm): ")) / 100  # Convert to meters
            
            if weight < 20 or weight > 300:
                print("Error: Weight must be between 20kg and 300kg")
                return
            
            if height < 1.0 or height > 2.5:
                print("Error: Height must be between 100cm and 250cm")
                return
            
            bmi, (category, message) = self.calculate_bmi(weight, height)
            
            # Display results
            print(f"\n🎯 Your Results:")
            print(f"BMI: {bmi:.1f}")
            print(f"Category: {category}")
            print(f"Recommendation: {message}")
            
            # Save to history
            entry = {
                'bmi': round(bmi, 1),
                'weight': weight,
                'height': height,
                'category': category,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.history.append(entry)
            self.save_history()
            
            print("✓ Entry saved to history!")
            
        except ValueError:
            print("Error: Please enter valid numbers")
        except ZeroDivisionError:
            print("Error: Height cannot be zero")

    def clear_history(self):
        """Clear all history"""
        if self.history and input("Are you sure? (y/n): ").lower() == 'y':
            self.history = []
            self.save_history()
            print("History cleared!")
        else:
            print("Clear cancelled.")

if __name__ == "__main__":
    calculator = SimpleBMICalculator()
    calculator.run()