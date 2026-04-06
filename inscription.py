import customtkinter as ctk
from tkinter import messagebox
from database import get_connection


class InscriptionPage:
    def __init__(self, root):
        self.root = root

        for widget in self.root.winfo_children():
            widget.destroy()

        self.label = ctk.CTkLabel(
            self.root,
            text="Inscription",
            font=("Arial", 24, "bold")
        )
        self.label.pack(pady=20)

        self.btn_mode = ctk.CTkButton(
            self.root,
            text="Changer le mode",
            command=self.changer_apparence,
            width=250
        )
        self.btn_mode.pack(pady=10)

        self.button_back = ctk.CTkButton(
            self.root,
            text="Retour",
            command=self.retour,
            width=250
        )
        self.button_back.pack(pady=10)

        self.role = ctk.CTkComboBox(
            self.root,
            values=["Patient", "Médecin"],
            width=250
        )
        self.role.set("Patient")
        self.role.pack(pady=10)

        self.nom = ctk.CTkEntry(
            self.root,
            placeholder_text="Nom",
            width=250
        )
        self.nom.pack(pady=10)

        self.prenom = ctk.CTkEntry(
            self.root,
            placeholder_text="Prénom",
            width=250
        )
        self.prenom.pack(pady=10)

        self.age = ctk.CTkEntry(
            self.root,
            placeholder_text="Âge",
            width=250
        )
        self.age.pack(pady=10)

        self.telephone = ctk.CTkEntry(
            self.root,
            placeholder_text="Téléphone",
            width=250
        )
        self.telephone.pack(pady=10)

        self.email = ctk.CTkEntry(
            self.root,
            placeholder_text="Email",
            width=250
        )
        self.email.pack(pady=10)

        self.mot_de_passe = ctk.CTkEntry(
            self.root,
            placeholder_text="Mot de passe",
            show="*",
            width=250
        )
        self.mot_de_passe.pack(pady=10)

        self.btn = ctk.CTkButton(
            self.root,
            text="S'inscrire",
            command=self.inscrire,
            width=250
        )
        self.btn.pack(pady=20)

    def changer_apparence(self):
        mode_actuel = ctk.get_appearance_mode()

        if mode_actuel == "Dark":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")

    def inscrire(self):
        role = self.role.get()
        nom = self.nom.get().strip()
        prenom = self.prenom.get().strip()
        age = self.age.get().strip()
        telephone = self.telephone.get().strip()
        email = self.email.get().strip()
        mot_de_passe = self.mot_de_passe.get().strip()

        if nom == "" or prenom == "" or age == "" or telephone == "" or email == "" or mot_de_passe == "":
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return

        if not age.isdigit():
            messagebox.showerror("Erreur", "L'âge doit être un nombre")
            return

        if "@" not in email or "." not in email:
            messagebox.showerror("Erreur", "Veuillez entrer un email valide")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            if role == "Patient":
                query = """
                INSERT INTO patients (nom, prenom, age, telephone, email, mot_de_passe)
                VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(query, (nom, prenom, age, telephone, email, mot_de_passe))
            else:
                query = """
                INSERT INTO medecins (nom, prenom, specialite, telephone, email, mot_de_passe)
                VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(query, (nom, prenom, "", telephone, email, mot_de_passe))

            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Succès", f"Inscription réussie en tant que {role} !")

        except Exception as e:
            messagebox.showerror("Erreur", f"Une erreur est survenue : {str(e)}")

    def retour(self):
        from login import LoginPage
        LoginPage(self.root)