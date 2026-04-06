import customtkinter as ctk
from tkinter import messagebox
from database import get_connection


class LoginPage:
    def __init__(self, root):
        self.root = root

        for widget in self.root.winfo_children():
            widget.destroy()

        self.label_title = ctk.CTkLabel(
            self.root,
            text="Connexion",
            font=("Arial", 24, "bold")
        )
        self.label_title.pack(pady=20)

        self.label_welcome = ctk.CTkLabel(
            self.root,
            text="Bienvenue à la clinique !",
            font=("Arial", 14)
        )
        self.label_welcome.pack(pady=10)

        self.label_info = ctk.CTkLabel(
            self.root,
            text="Veuillez vous connecter pour accéder à votre compte",
            font=("Arial", 12)
        )
        self.label_info.pack(pady=10)

        self.btn_mode = ctk.CTkButton(
            self.root,
            text="Changer le mode",
            command=self.changer_apparence,
            width=250
        )
        self.btn_mode.pack(pady=10)

        self.role = ctk.CTkComboBox(
            self.root,
            values=["Patient", "Médecin"],
            width=250
        )
        self.role.set("Patient")
        self.role.pack(pady=10)

        self.email = ctk.CTkEntry(
            self.root,
            placeholder_text="Email",
            width=250
        )
        self.email.pack(pady=10)

        self.password = ctk.CTkEntry(
            self.root,
            placeholder_text="Mot de passe",
            show="*",
            width=250
        )
        self.password.pack(pady=10)

        self.btn_login = ctk.CTkButton(
            self.root,
            text="Se connecter",
            command=self.login,
            width=250
        )
        self.btn_login.pack(pady=20)

        self.label_inscription = ctk.CTkLabel(
            self.root,
            text="Vous n'avez pas de compte ?",
            font=("Arial", 12)
        )
        self.label_inscription.pack(pady=5)

        self.btn_inscription = ctk.CTkButton(
            self.root,
            text="S'inscrire",
            command=self.open_inscription,
            width=250
        )
        self.btn_inscription.pack(pady=10)

    def changer_apparence(self):
        mode_actuel = ctk.get_appearance_mode()

        if mode_actuel == "Dark":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")

    def open_inscription(self):
        from inscription import InscriptionPage
        InscriptionPage(self.root)

    def login(self):
        role = self.role.get()
        email = self.email.get().strip()
        password = self.password.get().strip()

        if email == "" or password == "":
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return

        if "@" not in email or "." not in email:
            messagebox.showerror("Erreur", "Veuillez entrer un email valide")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            if role == "Patient":
                query = "SELECT * FROM patients WHERE email=%s AND mot_de_passe=%s"
            else:
                query = "SELECT * FROM medecins WHERE email=%s AND mot_de_passe=%s"

            cursor.execute(query, (email, password))
            user = cursor.fetchone()

            cursor.close()
            conn.close()

            if user:
                messagebox.showinfo("Succès", f"Bienvenue {role} !")

                if role == "Patient":
                    from dashboard_patient import DashboardPatient
                    DashboardPatient(self.root, user)
                else:
                    from dashboard_medecin import DashboardMedecin
                    DashboardMedecin(self.root, user)
            else:
                messagebox.showerror("Erreur", "Email ou mot de passe incorrect")

        except Exception as e:
            messagebox.showerror("Erreur", str(e))