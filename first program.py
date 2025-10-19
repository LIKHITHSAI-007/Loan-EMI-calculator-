import tkinter as tk
from tkinter import messagebox
def calculate_emi():
    
    try:
        P = float(principal_entry.get())
        R = float(rate_entry.get())
        N = int(tenure_entry.get())
        r = R / 12 / 100
        EMI = (P * r * (1 + r)**N) / ((1 + r)**N - 1)
        messagebox.showinfo("EMI Result", f"Your Monthly EMI is: ₹{EMI:.2f}")
    except:
        messagebox.showerror("Error", "Please enter valid numbers")
# Main window
root = tk.Tk()
root.title("Loan EMI Calculator")
root.geometry("300x250")
# Labels and Entries
tk.Label(root, text="Loan Amount (₹):").pack(pady=5)
principal_entry = tk.Entry(root)
principal_entry.pack()
tk.Label(root, text="Annual Interest Rate (%):").pack(pady=5)
rate_entry = tk.Entry(root)
rate_entry.pack()
tk.Label(root, text="Tenure (Months):").pack(pady=5)
tenure_entry = tk.Entry(root)
tenure_entry.pack()
tk.Button(root, text="Calculate EMI", command=calculate_emi, bg="lightblue").pack(pady=15)
root.mainloop()