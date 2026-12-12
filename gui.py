import tkinter as tk
from logic import check_afr


# Main window
root = tk.Tk()
root.title("AFR Error")
root.geometry("500x500")
root.configure(background="lightblue")

mode = tk.StringVar(value="none")
count = 0

def calculation():
    global count
    try:
        afr = float(afr_entry.get())
    except ValueError:
        result.configure(text="Please enter a number", fg="red")
        return
    error, percent, status = check_afr(afr)
    count +=1
    count_label.configure(text=str(count))

    if status == "ok":
        mode.set("none")
        result.configure(text=f"Perfect! Error {error:+.2f} ({percent:+.1f}%)", fg="black")
    else:
        mode.set(status)
        result.configure(text=f"{status.upper()}: error: {error:+.2f} ({percent:+.2f}%)", fg="red" if status=="lean"else "green")

def reset():
    afr_entry.delete(0, tk.END)
    result.configure(text="INPUT...", fg="black")
    mode.set("none")
    afr_entry.focus()

# Count
tk.Label(root, text="Count =", font=("Arial", 10, "bold"), bg="blue").pack(side="left")
count_label = tk.Label(root, text='0')
count_label.pack(side="left")

# Heading
tk.Label(root, text="AFR Error", font=("Arial", 24, "bold"), bg="lightblue").pack(pady=25)

#Input heading
tk.Label(root, text="Enter AFR Reading:", font=("Arial", 14, "bold"), bg="lightblue").pack()

#Input box
afr_entry = tk.Entry(root, font=("Arial", 18, "bold"), justify="center")
afr_entry.pack(pady=15)

#Result display
result = tk.Label(root, text="Waiting for reading...", font=("Arial", 14, "bold"), bg="lightblue", justify="center")
result.pack(pady=25)

afr_entry.bind("<Return>", lambda event: calculation())
tk.Button(root, text="CALCULATE", bg="blue", fg="white",font=("Arial", 16, "bold"), width=15, command=calculation).pack(pady=10)

# Red Lean Button

tk.Radiobutton(root, text="LEAN", variable=mode, value="lean", bg= "red", fg= "white", selectcolor="darkred", font= ("Arial", 16, "bold"), width=15).pack(pady=10)

# Green Rich Button
tk.Radiobutton(root, text="RICH", variable=mode, value="rich", bg="green", fg="white", selectcolor="darkgreen", font= ("Arial", 16, "bold"), width=15).pack(pady=10)

# Reset Button
tk.Button(root, text="RESET", bg="gray", fg="white",font= ("Arial", 12, "bold"), width=15, command=reset).pack(pady=10)

if __name__=="__main__":
    root.mainloop()

