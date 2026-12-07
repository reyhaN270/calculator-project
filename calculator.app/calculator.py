import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator | ماشین حساب")
        self.root.geometry("340x510")
        self.root.minsize(340, 510)
        self.root.maxsize(600, 800)
        self.root.resizable(True, True)
        self.root.configure(bg="#780FC3")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        self.entry = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Segoe UI", 28, "bold"),
            bg="#252526",
            fg="white",
            bd=0,
            justify="right",
            state="readonly",
            readonlybackground="#252526"
        )
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=12, pady=20, ipady=15)

        for i in range(7):
            root.grid_rowconfigure(i, weight=1)
        for j in range(4):
            root.grid_columnconfigure(j, weight=1)

        self.create_buttons()
        self.bind_keyboard()

    def create_buttons(self):
        buttons = [
            ("C", 1, 0, "#d83b01"), ("⌫", 1, 1, "#3a3a3a"), ("%", 1, 2, "#3a3a3a"), ("÷", 1, 3, "#0078d4"),
            ("7", 2, 0, "#2d2d2d"), ("8", 2, 1, "#2d2d2d"), ("9", 2, 2, "#2d2d2d"), ("×", 2, 3, "#0078d4"),
            ("4", 3, 0, "#2d2d2d"), ("5", 3, 1, "#2d2d2d"), ("6", 3, 2, "#2d2d2d"), ("-", 3, 3, "#0078d4"),
            ("1", 4, 0, "#2d2d2d"), ("2", 4, 1, "#2d2d2d"), ("3", 4, 2, "#2d2d2d"), ("+", 4, 3, "#0078d4"),
            ("±", 5, 0, "#2d2d2d"), ("0", 5, 1, "#2d2d2d"), (".", 5, 2, "#2d2d2d"), ("=", 5, 3, "#107c10"),
        ]
        for (text, row, col, color) in buttons:
            btn = tk.Button(
                self.root,
                text=text,
                font=("Segoe UI", 16, "bold"),
                bg=color,
                fg="white",
                bd=0,
                activebackground="#4a4a4a",
                activeforeground="white",
                command=lambda t=text: self.on_button(t)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

    def on_button(self, char):
        if char == "C":
            self.clear_all()
        elif char == "⌫":
            self.backspace()
        elif char == "=":
            self.calculate()
        elif char == "±":
            self.toggle_sign()
        else:
            self.add_to_expression(char)

    def add_to_expression(self, char):
        if self.display_var.get() == "0" and char.isdigit():
            self.expression = char
        elif self.display_var.get() == "خطا":
            self.expression = char
        else:
            fake = {"÷": "/", "×": "*", "%": "/100"}
            real_char = fake.get(char, char)
            if self.expression == "0" and char.isdigit():
                self.expression = char
            else:
                self.expression += real_char
        show = self.expression.replace("/", "÷").replace("*", "×")
        self.display_var.set(show)

    def clear_all(self):
        self.expression = ""
        self.display_var.set("0")

    def backspace(self):
        self.expression = self.expression[:-1]
        if self.expression == "":
            self.display_var.set("0")
        else:
            show = self.expression.replace("/", "÷").replace("*", "×")
            self.display_var.set(show)

    def toggle_sign(self):
        try:
            value = float(self.expression)
            value = -value
            if value.is_integer():
                self.expression = str(int(value))
            else:
                self.expression = str(value)
            self.display_var.set(self.expression)
        except:
            return

    def calculate(self):
        try:
            result = eval(self.expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.expression = str(result)
            self.display_var.set(self.expression)
        except:
            self.expression = ""
            self.display_var.set("خطا")

    def bind_keyboard(self):
        self.root.bind("<Return>", lambda e: self.calculate())
        self.root.bind("<KP_Enter>", lambda e: self.calculate())
        self.root.bind("<BackSpace>", lambda e: self.backspace())
        self.root.bind("<Escape>", lambda e: self.clear_all())
        self.root.bind("<Key>", self.on_key)

    def on_key(self, event):
        ch = event.char
        if ch.isdigit() or ch in "+-*/.%":
            self.add_to_expression(ch)
        elif ch == "=":
            self.calculate()

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()