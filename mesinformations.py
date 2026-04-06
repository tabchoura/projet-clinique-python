import customtkinter as ctk


class MesInformationsPage:
    def __init__(self, parent, user):
        self.parent = parent
        self.user = user
        self.show()

    def show(self):
        title = ctk.CTkLabel(
            self.parent,
            text="Mes informations",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(20, 30))

        cadre = ctk.CTkFrame(self.parent)
        cadre.pack(padx=30, pady=20, fill="x")

        ctk.CTkLabel(cadre, text=f"ID Patient : {self.user[0]}", font=("Arial", 15)).pack(pady=10, padx=20, anchor="w")
        ctk.CTkLabel(cadre, text=f"Nom : {self.user[1]}", font=("Arial", 15)).pack(pady=10, padx=20, anchor="w")
        ctk.CTkLabel(cadre, text=f"Prénom : {self.user[2]}", font=("Arial", 15)).pack(pady=10, padx=20, anchor="w")
        ctk.CTkLabel(cadre, text=f"Âge : {self.user[3]}", font=("Arial", 15)).pack(pady=10, padx=20, anchor="w")
        ctk.CTkLabel(cadre, text=f"Téléphone : {self.user[4]}", font=("Arial", 15)).pack(pady=10, padx=20, anchor="w")
        ctk.CTkLabel(cadre, text=f"Email : {self.user[5]}", font=("Arial", 15)).pack(pady=10, padx=20, anchor="w")