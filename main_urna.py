import customtkinter as ctk
from core.database import DatabaseManager
from core.election_service import ElectionService
from ui.urna_view import UrnaView
import os

db = DatabaseManager(os.path.join("data", "urna.db"))
srv = ElectionService(db)
app = ctk.CTk(); app.attributes("-fullscreen", True); app.title("Urna")
UrnaView(app, srv).pack(fill="both", expand=True)
app.mainloop()