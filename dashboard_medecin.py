import customtkinter as ctk


class DashboardMedecin:
    def __init__(self, root):
        self.root = root
        
        for widget in self.root.winfo_children():
            widget.destroy()

        self.label = ctk.CTkLabel(
            self.root,
            text="Dashboard Médecin",
            font=("Arial", 24, "bold")
        )
        self.label.pack(pady=20)

        self.btn_patients = ctk.CTkButton(
            self.root,
            text="Liste des patients"
        )
        self.btn_patients.pack(pady=10)

        self.btn_prescriptions = ctk.CTkButton(
            self.root,
            text="Prescriptions"
        )
        self.btn_prescriptions.pack(pady=10)

        self.btn_logout = ctk.CTkButton(
            self.root,
            text="Se déconnecter",
            command=self.logout
        )
        self.btn_logout.pack(pady=20)

    def logout(self):
        from login import LoginPage
        LoginPage(self.root)