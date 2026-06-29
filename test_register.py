import customtkinter as ctk
from register import RegisterPage

app = ctk.CTk()
app.geometry("1200x700")

page = RegisterPage(app)
page.pack(fill="both", expand=True)

app.mainloop()