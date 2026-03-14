import customtkinter as ctk
from core.database import DatabaseManager
from core.election_service import ElectionService
from ui.gestao_view import GestaoView
import os

db = DatabaseManager(os.path.join("data", "urna.db"))
srv = ElectionService(db)
app = ctk.CTk(); app.geometry("800x600"); app.title("Gestão")
GestaoView(app, srv).pack(fill="both", expand=True)
app.mainloop()