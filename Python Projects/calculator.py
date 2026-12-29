import tkinter as tk

def calculate(op):
    try:
        a = float(first.get())
        b = float(second.get())
        ops = {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b}
        result.config(text=f"{ops[op]():g}")
    except (ValueError, ZeroDivisionError):
        result.config(text="Check numbers or division by zero")

root = tk.Tk()
root.title("Calculator")
root.geometry("400x460")
root.configure(bg="#111827")
root.resizable(False, False)
tk.Label(root, text="CALCULATOR", bg="#111827", fg="#a5b4fc", font=("Segoe UI", 12, "bold")).pack(pady=(24, 4))
tk.Label(root, text="Let's calculate", bg="#111827", fg="white", font=("Segoe UI", 22, "bold")).pack()
first = tk.Entry(root, font=("Segoe UI", 16), justify="center")
first.pack(pady=(20, 8), ipady=6)
second = tk.Entry(root, font=("Segoe UI", 16), justify="center")
second.pack(pady=8, ipady=6)
buttons = tk.Frame(root, bg="#111827")
buttons.pack(pady=18)
for op in ("+", "-", "*", "/"):
    tk.Button(buttons, text=op, command=lambda op=op: calculate(op), bg="#6366f1", fg="white", font=("Segoe UI", 16, "bold"), width=4, relief="flat").pack(side="left", padx=4)
result = tk.Label(root, text="Enter two numbers", bg="#111827", fg="white", font=("Segoe UI", 16))
result.pack(pady=10)
root.mainloop()