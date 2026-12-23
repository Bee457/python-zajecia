# Zad 10.1
import random
import tkinter as tk

class Application(tk.Frame):

    def __init__(self, master=None, title="Rzut kostka"):
        tk.Frame.__init__(self, master)
        self.master = master
        self.master.title(title)
        self.master.resizable(width=False, height=False)
        self.grid(padx=20, pady=20)

        self.liczba_rzutow = 0
        self.create_widgets()

    def create_widgets(self):
        self.title_label = tk.Label(self, text="Rzut kostka szescienna", font=("Helvetica", 14, "bold"))
        self.title_label.grid(row=0, column=0, pady=10)

        self.dice_frame = tk.Frame(self, relief=tk.RAISED, borderwidth=3, bg="white")
        self.dice_frame.grid(row=1, column=0, pady=10)

        self.result_label = tk.Label(self.dice_frame, text="-", font=("Helvetica", 48, "bold"), width=3, height=1, bg="white", fg="black")
        self.result_label.grid(row=0, column=0, padx=15, pady=10)

        self.count_label = tk.Label(self, text="Liczba rzutow: 0", font=("Helvetica", 11))
        self.count_label.grid(row=2, column=0, pady=5)

        self.roll_button = tk.Button(self, text="Rzut kostka", width=15, height=2, font=("Helvetica", 11, "bold"), command=self.roll)
        self.roll_button.grid(row=3, column=0, pady=5)

        self.quit_button = tk.Button(self, text="Wyjscie", width=15, command=self.master.quit)
        self.quit_button.grid(row=4, column=0, pady=5)

    def roll(self):
        wynik = random.randint(1, 6)
        self.liczba_rzutow += 1
        self.result_label["text"] = str(wynik)
        self.count_label["text"] = "Liczba rzutow: {}".format(self.liczba_rzutow)

if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
