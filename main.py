import tkinter as tk
from tkinter import messagebox
from EGmodul import EGPakli, EGido

class APP:
    def __init__(self, root):
        self.root = root
        self.root.title("APP")
        self.root.configure(bg="white")

        self.ido = 100
        self.pakli = EGPakli()
        self.lapok = self.pakli.parok()
        self.felforditva = []
        self.gombok = []
        self.parok = 0

        self.lbl = tk.Label(root, text="Idő: 100", font=("Arial", 18), bg="white")
        self.lbl.pack(pady=10)

        self.keret = tk.Frame(root, bg="white")
        self.keret.pack()

        for i in range(16):
            b = tk.Button(self.keret, text="", width=10, height=5, bg="black",
                          command=lambda i=i: self.fordit(i))
            b.grid(row=i//4, column=i%4, padx=5, pady=5)
            self.gombok.append(b)

        self.visszaszam()

    def fordit(self, i):
        if len(self.felforditva) == 2:
            return
        g = self.gombok[i]
        g.configure(bg=self.lapok[i])
        g.configure(state="disabled")
        self.felforditva.append(i)
        if len(self.felforditva) == 2:
            self.root.after(600, self.ellenoriz)

    def ellenoriz(self):
        a, b = self.felforditva
        if self.lapok[a] == self.lapok[b]:
            self.gombok[a].configure(bg="white", state="disabled")
            self.gombok[b].configure(bg="white", state="disabled")
            self.parok += 1
            if self.parok == 8:
                messagebox.showinfo("Győzelem", "Nyertél!")
                self.root.destroy()
        else:
            for i in self.felforditva:
                g = self.gombok[i]
                g.configure(bg="black")
                g.configure(state="normal")
        self.felforditva = []

    def visszaszam(self):
        self.ido = EGido(self.ido - 1)
        self.lbl.configure(text=f"Idő: {self.ido}")
        if self.ido <= 0:
            messagebox.showerror("Hiba", "Lejárt az idő!")
            self.root.destroy()
            return
        self.root.after(1000, self.visszaszam)

root = tk.Tk()
app = APP(root)
root.mainloop()
