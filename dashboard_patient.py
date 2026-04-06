import customtkinter as ctk
from login import LoginPage
from mesinformations import MesInformationsPage
from mesreservations import MesReservationsPage
from mesprescriptions import MesPrescriptionsPage


class DashboardPatient:
    def __init__(self, root, user):
        self.root = root
        self.user = user

        for widget in self.root.winfo_children():
            widget.destroy()

        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.sidebar = ctk.CTkFrame(self.main_frame, width=200)
        self.sidebar.pack(side="left", fill="y", padx=10, pady=10)
        self.sidebar.pack_propagate(False)

        self.content_frame = ctk.CTkFrame(self.main_frame)
        self.content_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        self.build_sidebar()
        self.show_infos()

    def build_sidebar(self):
        ctk.CTkLabel(
            self.sidebar,
            text="CLINIQUE",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        ctk.CTkButton(
            self.sidebar,
            text="Mes informations",
            width=150,
            command=self.show_infos
        ).pack(pady=10)

        ctk.CTkButton(
            self.sidebar,
            text="Mes rendez-vous",
            width=150,
            command=self.show_rdv
        ).pack(pady=10)

        ctk.CTkButton(
            self.sidebar,
            text="Mes prescriptions",
            width=150,
            command=self.show_prescriptions
        ).pack(pady=10)

        ctk.CTkButton(
            self.sidebar,
            text="Changer mode",
            width=150,
            command=self.changer_apparence
        ).pack(pady=10)

        ctk.CTkButton(
            self.sidebar,
            text="Déconnexion",
            width=150,
            fg_color="red",
            hover_color="darkred",
            command=self.logout
        ).pack(pady=20)

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_infos(self):
        self.clear_content()
        MesInformationsPage(self.content_frame, self.user)

    def show_rdv(self):
        self.clear_content()
        MesReservationsPage(self.content_frame, self.user)

    def show_prescriptions(self):
        self.clear_content()
        MesPrescriptionsPage(self.content_frame, self.user)

    def changer_apparence(self):
        mode_actuel = ctk.get_appearance_mode()
        if mode_actuel == "Dark":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")

    def logout(self):
        LoginPage(self.root)