import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime

APP_NAME = "2DS CLEANER"
PROTECTED = {"boot.firm", "boot.3dsx"}

class Cleaner(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("760x560")
        self.minsize(650, 480)
        self.configure(bg="#101827")
        self.sd_path = tk.StringVar()
        self.status = tk.StringVar(value="Choisis la carte SD de ta Nintendo 2DS/3DS.")
        self._ui()

    def _ui(self):
        tk.Label(self, text="2DS CLEANER", bg="#101827", fg="white",
                 font=("Segoe UI", 26, "bold")).pack(pady=(24, 4))
        tk.Label(self, text="Analyse prudente de la carte SD — sauvegarde avant nettoyage",
                 bg="#101827", fg="#aab7ca", font=("Segoe UI", 10)).pack(pady=(0, 20))

        panel = tk.Frame(self, bg="#1c293b", padx=22, pady=20)
        panel.pack(fill="x", padx=28)
        tk.Label(panel, text="CARTE SD", bg="#1c293b", fg="white",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        line = tk.Frame(panel, bg="#1c293b")
        line.pack(fill="x", pady=(10, 0))
        tk.Entry(line, textvariable=self.sd_path, font=("Segoe UI", 11),
                 bg="#0f1724", fg="white", insertbackground="white",
                 relief="flat").pack(side="left", fill="x", expand=True, ipady=9)
        tk.Button(line, text="PARCOURIR", command=self.choose,
                  bg="#34465f", fg="white", relief="flat", padx=14,
                  pady=8).pack(side="left", padx=(10, 0))

        self.analyze_btn = tk.Button(self, text="ANALYSER LA CARTE SD",
                    command=self.analyze, bg="#2775c7", fg="white",
                    activebackground="#1e5d9f", relief="flat",
                    font=("Segoe UI", 12, "bold"), pady=13)
        self.analyze_btn.pack(fill="x", padx=28, pady=(18, 10))

        self.clean_btn = tk.Button(self, text="NETTOYER LUMA3DS",
                    command=self.clean, bg="#d62828", fg="white",
                    activebackground="#a91f1f", relief="flat",
                    font=("Segoe UI", 15, "bold"), pady=16, state="disabled")
        self.clean_btn.pack(fill="x", padx=28)

        self.output = tk.Text(self, height=10, bg="#0b1220", fg="#d8e2f0",
                              insertbackground="white", relief="flat",
                              font=("Consolas", 10), padx=12, pady=10)
        self.output.pack(fill="both", expand=True, padx=28, pady=16)
        tk.Label(self, textvariable=self.status, bg="#101827", fg="#aab7ca",
                 font=("Segoe UI", 9)).pack(pady=(0, 12))

    def choose(self):
        path = filedialog.askdirectory(title="Sélectionne la racine de la carte SD")
        if path:
            self.sd_path.set(path)
            self.clean_btn.config(state="disabled")
            self.output.delete("1.0", "end")

    def analyze(self):
        path = self.sd_path.get().strip()
        if not path or not os.path.isdir(path):
            messagebox.showerror("Carte SD", "Sélectionne un dossier de carte SD valide.")
            return
        self.output.delete("1.0", "end")
        self.output.insert("end", f"Carte sélectionnée : {path}\n\n")
        luma = os.path.join(path, "luma")
        if os.path.isdir(luma):
            self.output.insert("end", "Dossier détecté : /luma\n")
            self.output.insert("end", "Contenu :\n")
            try:
                for name in sorted(os.listdir(luma)):
                    self.output.insert("end", f"  • luma/{name}\n")
            except OSError as exc:
                self.output.insert("end", f"Impossible de lire /luma : {exc}\n")
            self.output.insert("end", "\nLe dossier /luma peut contenir des réglages et fichiers utiles.\n")
            self.output.insert("end", "Le nettoyage proposé le déplacera dans une sauvegarde, sans le détruire.\n")
            self.clean_btn.config(state="normal")
        else:
            self.output.insert("end", "Aucun dossier /luma trouvé à la racine.\n")
            self.clean_btn.config(state="disabled")
        for filename in sorted(PROTECTED):
            if os.path.exists(os.path.join(path, filename)):
                self.output.insert("end", f"Fichier protégé conservé : /{filename}\n")
        self.status.set("Analyse terminée. Aucun fichier n'a été modifié.")

    def clean(self):
        path = self.sd_path.get().strip()
        luma = os.path.join(path, "luma")
        if not os.path.isdir(luma):
            messagebox.showinfo("Nettoyage", "Le dossier /luma n'existe plus.")
            return
        warning = ("Cette opération déplacera le dossier /luma dans une sauvegarde "
                   "sur la carte SD. Elle ne désinstalle PAS le custom firmware.\n\n"
                   "Les fichiers boot.firm et boot.3dsx ne seront pas touchés.\n\n"
                   "Continuer ?")
        if not messagebox.askyesno("Confirmer le nettoyage", warning):
            return
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_root = os.path.join(path, f"2DS_CLEANER_BACKUP_{stamp}")
        os.makedirs(backup_root, exist_ok=False)
        destination = os.path.join(backup_root, "luma")
        try:
            shutil.move(luma, destination)
        except Exception as exc:
            try:
                os.rmdir(backup_root)
            except OSError:
                pass
            messagebox.showerror("Erreur", f"Le déplacement a échoué :\n{exc}")
            return
        self.output.insert("end", f"\nDossier /luma déplacé vers :\n{destination}\n")
        self.output.insert("end", "Sauvegarde conservée. Vérifie ta console avant de supprimer cette sauvegarde.\n")
        self.clean_btn.config(state="disabled")
        self.status.set("Nettoyage terminé avec sauvegarde. Le CFW n'est pas désinstallé.")

if __name__ == "__main__":
    Cleaner().mainloop()
