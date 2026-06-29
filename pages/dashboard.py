import customtkinter as ctk
from config import FONT


class DashboardPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        title = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=(FONT, 30, "bold")
        )
        title.pack(pady=30)

        info = ctk.CTkLabel(
            self,
            text="Welcome to AI Face Recognition Attendance System"
        )
        info.pack()