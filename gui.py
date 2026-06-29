"""
=========================================
Face Recognition Attendance System
Main GUI
=========================================
"""

import customtkinter as ctk
from datetime import datetime

from config import *

ctk.set_appearance_mode(THEME)
ctk.set_default_color_theme(COLOR_THEME)


class MainGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        self.minsize(1200, 700)

        # ---------------- Layout ----------------

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ---------------- Sidebar ----------------

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        # ---------------- Main Area ----------------

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=0
        )

        self.main_frame.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.main_frame.grid_rowconfigure(1, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)

        self.create_sidebar()

        self.create_topbar()

        self.create_dashboard()

        self.update_clock()

    # =================================================

    def create_sidebar(self):

        title = ctk.CTkLabel(
            self.sidebar,
            text="FACE\nATTENDANCE",
            font=(FONT, 24, "bold")
        )

        title.pack(pady=(30, 40))

        self.dashboard_btn = ctk.CTkButton(
            self.sidebar,
            text="Dashboard",
            command=self.show_dashboard
        )

        self.dashboard_btn.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.register_btn = ctk.CTkButton(
            self.sidebar,
            text="Register Student",
            command=lambda: self.show_page("Register Student")
        )

        self.register_btn.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.train_btn = ctk.CTkButton(
            self.sidebar,
            text="Train Model",
            command=lambda: self.show_page("Train Model")
        )

        self.train_btn.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.attendance_btn = ctk.CTkButton(
            self.sidebar,
            text="Start Attendance",
            command=lambda: self.show_page("Attendance")
        )

        self.attendance_btn.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.records_btn = ctk.CTkButton(
            self.sidebar,
            text="Attendance Records",
            command=lambda: self.show_page("Records")
        )

        self.records_btn.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.settings_btn = ctk.CTkButton(
            self.sidebar,
            text="Settings",
            command=lambda: self.show_page("Settings")
        )

        self.settings_btn.pack(
            fill="x",
            padx=15,
            pady=5
        )

        self.exit_btn = ctk.CTkButton(
            self.sidebar,
            text="Exit",
            fg_color="red",
            command=self.destroy
        )

        self.exit_btn.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )

    # =================================================

    def create_topbar(self):

        self.topbar = ctk.CTkFrame(
            self.main_frame,
            height=60
        )

        self.topbar.grid(
            row=0,
            column=0,
            sticky="ew"
        )

        self.page_title = ctk.CTkLabel(
            self.topbar,
            text="Dashboard",
            font=(FONT, 24, "bold")
        )

        self.page_title.pack(
            side="left",
            padx=20
        )

        self.clock = ctk.CTkLabel(
            self.topbar,
            text=""
        )

        self.clock.pack(
            side="right",
            padx=20
        )

    # =================================================



    def create_dashboard(self):

        self.page_container = ctk.CTkFrame(
            self.main_frame
        )

        self.page_container.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=20,
            pady=20
        )

        self.page_container.grid_rowconfigure(
            0,
            weight=1
        )

        self.page_container.grid_columnconfigure(
            0,
            weight=1
        )

        self.pages = {}

        page_names = [

            "Dashboard",

            "Register Student",

            "Train Model",

            "Attendance",

            "Records",

            "Settings"

        ]

        for name in page_names:

            frame = ctk.CTkFrame(
                self.page_container
            )

            frame.grid(
                row=0,
                column=0,
                sticky="nsew"
            )

            title = ctk.CTkLabel(
                frame,
                text=name,
                font=(FONT,28,"bold")
            )

            title.pack(
                pady=40
            )

            info = ctk.CTkLabel(
                frame,
                text=f"{name} Page"
            )

            info.pack()

            self.pages[name] = frame

        self.show_page("Dashboard")



    # =================================================

    def show_dashboard(self):

        self.show_page("Dashboard")

    # =================================================

    def show_page(self, page):

        self.page_title.configure(
            text=page
        )

        self.pages[page].tkraise()

    # ================================================= 

    def update_clock(self):

        self.clock.configure(
            text=datetime.now().strftime(
                "%d %B %Y   %I:%M:%S %p"
            )
        )

        self.after(
            1000,
            self.update_clock
        )