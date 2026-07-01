import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pickle
import pandas as pd

class CarPricePredictorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Car Price Prediction")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        
        try:
            with open("model.pkl", "rb") as f:
                self.model = pickle.load(f)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load model.pkl: {str(e)}")
            self.root.destroy()
            return

        self.left_panel = tk.Frame(self.root, bg="#1E293B", width=400, height=600)
        self.left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=False)
        self.left_panel.pack_propagate(False)

        self.right_panel = tk.Frame(self.root, bg="#FFFFFF", width=600, height=600)
        self.right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.right_panel.pack_propagate(False)

        self.title_label = tk.Label(
            self.left_panel, 
            text="Car Price Prediction", 
            font=("Helvetica", 24, "bold"), 
            fg="#FFFFFF", 
            bg="#1E293B"
        )
        self.title_label.pack(pady=(50, 40))

        self.year_label = tk.Label(
            self.left_panel, 
            text="Manufacturing Year", 
            font=("Helvetica", 12), 
            fg="#94A3B8", 
            bg="#1E293B"
        )
        self.year_label.pack(anchor="w", padx=40, pady=(10, 5))
        
        self.year_entry = tk.Entry(
            self.left_panel, 
            font=("Helvetica", 12), 
            bg="#334155", 
            fg="#FFFFFF", 
            insertbackground="white", 
            bd=0, 
            highlightthickness=1, 
            highlightbackground="#475569"
        )
        self.year_entry.pack(fill=tk.X, padx=40, ipady=8)

        self.km_label = tk.Label(
            self.left_panel, 
            text="Kilometers Driven", 
            font=("Helvetica", 12), 
            fg="#94A3B8", 
            bg="#1E293B"
        )
        self.km_label.pack(anchor="w", padx=40, pady=(20, 5))
        
        self.km_entry = tk.Entry(
            self.left_panel, 
            font=("Helvetica", 12), 
            bg="#334155", 
            fg="#FFFFFF", 
            insertbackground="white", 
            bd=0, 
            highlightthickness=1, 
            highlightbackground="#475569"
        )
        self.km_entry.pack(fill=tk.X, padx=40, ipady=8)

        self.predict_button = tk.Button(
            self.left_panel, 
            text="Predict Price", 
            font=("Helvetica", 12, "bold"), 
            bg="#2563EB", 
            fg="#FFFFFF", 
            activebackground="#1D4ED8", 
            activeforeground="#FFFFFF", 
            bd=0, 
            cursor="hand2", 
            command=self.predict_price
        )
        self.predict_button.pack(fill=tk.X, padx=40, pady=40, ipady=10)

        self.result_label = tk.Label(
            self.left_panel, 
            text="", 
            font=("Helvetica", 22, "bold"), 
            fg="#22C55E", 
            bg="#1E293B"
        )
        self.result_label.pack(pady=20)

        try:
            img = Image.open("graph.png")
            img = img.resize((560, 560), Image.Resampling.LANCZOS)
            self.photo = ImageTk.PhotoImage(img)
            self.graph_label = tk.Label(self.right_panel, image=self.photo, bg="#FFFFFF")
            self.graph_label.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
        except Exception:
            self.graph_label = tk.Label(
                self.right_panel, 
                text="Graph could not be loaded.", 
                font=("Helvetica", 14), 
                fg="#EF4444", 
                bg="#FFFFFF"
            )
            self.graph_label.pack(expand=True)

    def predict_price(self):
        try:
            year = float(self.year_entry.get().strip())
            km = float(self.km_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numerical values for Year and Kilometers.")
            return

        try:
            input_data = pd.DataFrame({
                "year": [year],
                "kms_driven": [km]
            })
            prediction = self.model.predict(input_data)
            predicted_value = prediction[0]
            
            if hasattr(predicted_value, "__len__") and not isinstance(predicted_value, (str, bytes)):
                predicted_value = predicted_value[0]
                
            self.result_label.config(
                text=f"Predicted Price\n₹ {predicted_value:,.2f}"
            )
        except Exception as e:
            messagebox.showerror("Prediction Error", f"An error occurred during prediction: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CarPricePredictorApp(root)
    root.mainloop()