import customtkinter as ctk
from config import FONT


class RecordsPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        title = ctk.CTkLabel(
            self,
            text="Attendance Records",
            font=(FONT, 30, "bold")
        )
        title.pack(pady=30)