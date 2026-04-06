import customtkinter as ctk
from login import LoginPage

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Clinique")
        self.root.geometry("600x500")

        self.scrollable_frame = ctk.CTkScrollableFrame(
            self.root,
            width=550,
            height=450
        )
        self.scrollable_frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.login_page = LoginPage(self.scrollable_frame)

  

if __name__ == "__main__":
    app = App()
    app.root.mainloop()