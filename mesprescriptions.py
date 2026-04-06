import customtkinter as ctk


class MesPrescriptionsPage:
    def __init__(self, parent, user):
        self.parent = parent
        self.user = user
        self.show()

    def show(self):
        title = ctk.CTkLabel(
            self.parent,
            text="Mes prescriptions",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(20, 25))

        cadre = ctk.CTkFrame(self.parent)
        cadre.pack(padx=30, pady=20, fill="x")

        ctk.CTkLabel(
            cadre,
            text="Ici tu pourras afficher les prescriptions du patient connecté.",
            font=("Arial", 15)
        ).pack(pady=20, padx=20, anchor="w")