import tkinter as tk

class ModernCalc:
    def __init__(self, master):
        self.master = master
        master.title("PyCalc")
        master.configure(bg="#2c3e50")

        # Display area
        self.screen = tk.Entry(master, font=('Segoe UI', 20), bg="#ecf0f1", 
                              fg="#2c3e50", justify='right', bd=0)
        self.screen.pack(fill="both", padx=10, pady=20, ipady=15)

        # Container for buttons
        self.btn_frame = tk.Frame(master, bg="#2c3e50")
        self.btn_frame.pack()

        self.setup_buttons()

    def setup_buttons(self):
        # Changed the layout slightly to look unique
        layout = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+']
        ]

        for r, row_list in enumerate(layout):
            for c, label in enumerate(row_list):
                btn = tk.Button(self.btn_frame, text=label, width=5, height=2,
                                font=('Segoe UI', 12, 'bold'),
                                bg="#34495e", fg="white", relief="flat",
                                command=lambda char=label: self.handle_press(char))
                btn.grid(row=r, column=c, padx=3, pady=3)

    def handle_press(self, char):
        if char == '=':
            try:
                # Direct calculation
                ans = eval(self.screen.get())
                self.screen.delete(0, tk.END)
                self.screen.insert(0, str(ans))
            except Exception:
                self.screen.delete(0, tk.END)
                self.screen.insert(0, "Error")
        elif char == 'C':
            self.screen.delete(0, tk.END)
        else:
            self.screen.insert(tk.END, char)

if __name__ == "__main__":
    app = tk.Tk()
    ModernCalc(app)
    app.mainloop()
