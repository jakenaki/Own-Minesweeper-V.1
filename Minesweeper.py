import tkinter as tk
import random
from tkinter import messagebox

# ==============================
# Miinaharava (ChatGPT + sinä)
# ==============================

class Miinaharava:
    def __init__(self, root, koko=10, miinat=10):
        self.root = root
        self.koko = koko
        self.miinat = miinat
        self.ruudut = {}
        self.pelilauta = [[0 for _ in range(koko)] for _ in range(koko)]
        self.avaa_ruudut = set()

        self.luo_pelilauta()
        self.aseta_miinat()

    def luo_pelilauta(self):
        for r in range(self.koko):
            for c in range(self.koko):
                btn = tk.Button(self.root, width=3, height=1, font=("Arial", 12, "bold"),
                                command=lambda r=r, c=c: self.avaa(r, c))
                btn.grid(row=r, column=c)
                self.ruudut[(r, c)] = btn

    def aseta_miinat(self):
        miinat = random.sample(range(self.koko*self.koko), self.miinat)
        for m in miinat:
            r, c = divmod(m, self.koko)
            self.pelilauta[r][c] = "X"
            # Lisää numerot naapureihin
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < self.koko and 0 <= nc < self.koko and self.pelilauta[nr][nc] != "X":
                        self.pelilauta[nr][nc] += 1

    def avaa(self, r, c):
        if (r, c) in self.avaa_ruudut:
            return
        self.avaa_ruudut.add((r, c))
        btn = self.ruudut[(r, c)]

        if self.pelilauta[r][c] == "X":
            btn.config(text="💣", bg="red", disabledforeground="black")
            self.game_over(False)
        else:
            numero = self.pelilauta[r][c]
            btn.config(text=str(numero) if numero > 0 else "", bg="lightgrey", state="disabled",
                       disabledforeground="blue")
            if numero == 0:
                # Avaa automaattisesti naapurit
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        nr, nc = r+dr, c+dc
                        if 0 <= nr < self.koko and 0 <= nc < self.koko:
                            self.avaa(nr, nc)

        # Tarkista voitto
        if self.voitto():
            self.game_over(True)

    def voitto(self):
        return len(self.avaa_ruudut) == self.koko*self.koko - self.miinat

    def game_over(self, voitto):
        for (r, c), btn in self.ruudut.items():
            if self.pelilauta[r][c] == "X":
                btn.config(text="💣", bg="red", disabledforeground="black")
        if voitto:
            messagebox.showinfo("Voitto!", "Onneksi olkoon, voitit pelin! 🎉")
        else:
            messagebox.showerror("Hävisit!", "Osuit miinaan! 💥")
        self.root.quit()


# Käynnistetään peli
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Miinaharava 🧨")
    peli = Miinaharava(root)
    root.mainloop()
