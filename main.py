from math import exp
import tkinter as tk
from tkinter import messagebox


class Function(object):
    """Базовий клас Function для варіанта 9 (i = 9)."""

    def __init__(self, x=0.0, i=9):
        self.x = float(x)
        self.i = int(i)

    def f(self):
        """Обчислює значення f(x) у поточній точці self.x."""
        return (self.i * self.x) / (2.5 * self.i + self.x / self.i) + (exp(self.x)) ** (self.i + 1)


class Function2(Function):
    """Похідний клас Function2 із табулюванням на проміжку [xmin, xmax]."""

    def __init__(self, x=0.0, i=9):
        super().__init__(x, i)

    def flist(self, xmin, xmax, dx):
        """Повертає список пар (x, f(x)) в межах [xmin, xmax] з кроком dx."""
        values = []
        curr_x = float(xmin)
        while curr_x <= xmax + 1e-9:
            self.x = 0.0 if abs(curr_x) < 1e-9 else round(curr_x, 4)
            values.append((self.x, self.f()))
            curr_x += dx
        return values


class App(tk.Frame):
    """Графічний інтерфейс Tkinter для роботи з класом Function2."""

    def __init__(self, master=None):
        super().__init__(master, padx=12, pady=12)
        self.master = master
        self.master.title("ЛР 21 — Графічний інтерфейс Tkinter (Варіант 9)")
        self.master.resizable(False, False)
        self.pack()

        self.func_obj = Function2(i=9)
        self.create_widgets()

    def create_widgets(self):
        # --- Блок 1: Обчислення f(x) в одній точці ---
        frame_single = tk.LabelFrame(self, text="Обчислення f(x) у заданій точці (i = 9)", padx=10, pady=8)
        frame_single.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        tk.Label(frame_single, text="Введіть x:").grid(row=0, column=0, sticky="w")
        self.var_x = tk.StringVar(value="0.0")
        self.entry_x = tk.Entry(frame_single, textvariable=self.var_x, width=12)
        self.entry_x.grid(row=0, column=1, padx=6)

        self.btn_calc = tk.Button(frame_single, text="Обчислити f(x)", command=self.calc_single)
        self.btn_calc.grid(row=0, column=2, padx=6)

        self.var_res = tk.StringVar(value="f(x) = ...")
        self.lbl_res = tk.Label(frame_single, textvariable=self.var_res, font=("Arial", 10, "bold"), fg="blue")
        self.lbl_res.grid(row=1, column=0, columnspan=3, sticky="w", pady=(6, 0))

        # --- Блок 2: Табулювання списку значень на проміжку [xmin, xmax] ---
        frame_list = tk.LabelFrame(self, text="Табулювання функції flist(xmin, xmax, dx)", padx=10, pady=8)
        frame_list.grid(row=1, column=0, sticky="ew")

        tk.Label(frame_list, text="xmin:").grid(row=0, column=0, sticky="w")
        self.var_xmin = tk.StringVar(value="-1.0")
        tk.Entry(frame_list, textvariable=self.var_xmin, width=8).grid(row=0, column=1, padx=4)

        tk.Label(frame_list, text="xmax:").grid(row=0, column=2, sticky="w")
        self.var_xmax = tk.StringVar(value="1.0")
        tk.Entry(frame_list, textvariable=self.var_xmax, width=8).grid(row=0, column=3, padx=4)

        tk.Label(frame_list, text="dx:").grid(row=0, column=4, sticky="w")
        self.var_dx = tk.StringVar(value="0.2")
        tk.Entry(frame_list, textvariable=self.var_dx, width=8).grid(row=0, column=5, padx=4)

        self.btn_list = tk.Button(frame_list, text="Побудувати список значень", command=self.calc_list)
        self.btn_list.grid(row=1, column=0, columnspan=6, sticky="ew", pady=8)

        # Список Listbox зі смугою прокручування Scrollbar для виведення результатів
        list_container = tk.Frame(frame_list)
        list_container.grid(row=2, column=0, columnspan=6, sticky="ew")

        scrollbar = tk.Scrollbar(list_container, orient=tk.VERTICAL)
        self.listbox = tk.Listbox(list_container, width=42, height=10, yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)

        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def calc_single(self):
        try:
            x_val = float(self.var_x.get().replace(",", "."))
            self.func_obj.x = x_val
            y_val = self.func_obj.f()
            self.var_res.set(f"f({x_val}) = {y_val:.5f}")
        except ValueError:
            messagebox.showerror("Помилка вводу", "Введіть коректне числове значення x!")
        except ZeroDivisionError:
            messagebox.showerror("Помилка обчислення", "Ділення на нуль у знаменнику функції!")

    def calc_list(self):
        try:
            xmin = float(self.var_xmin.get().replace(",", "."))
            xmax = float(self.var_xmax.get().replace(",", "."))
            dx = float(self.var_dx.get().replace(",", "."))

            if xmin >= xmax or dx <= 0:
                messagebox.showwarning("Некоректні межі", "Потрібно, щоб xmin < xmax та dx > 0!")
                return

            self.listbox.delete(0, tk.END)
            results = self.func_obj.flist(xmin, xmax, dx)
            for x_val, y_val in results:
                self.listbox.insert(tk.END, f"x = {x_val:6.2f}   |   f(x) = {y_val:12.5f}")
        except ValueError:
            messagebox.showerror("Помилка вводу", "Перевірте правильність числових значень xmin, xmax, dx!")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(master=root)
    app.mainloop()
