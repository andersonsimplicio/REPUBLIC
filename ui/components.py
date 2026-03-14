import customtkinter as ctk

class TabelaZebra(ctk.CTkFrame):
    def __init__(self, master, colunas, **kwargs):
        super().__init__(master, fg_color="#EBEDEF", corner_radius=10, **kwargs)
        h = ctk.CTkFrame(self, fg_color="#34495E", height=40); h.pack(fill="x")
        for col in colunas:
            ctk.CTkLabel(h, text=col, text_color="white", font=("Arial", 12, "bold")).pack(side="left", expand=True, fill="x")
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent"); self.scroll.pack(fill="both", expand=True)

    def limpar(self):
        for w in self.scroll.winfo_children(): w.destroy()

    def adicionar_linha(self, valores, cor="#FFFFFF", widgets_extras=None):
        f = ctk.CTkFrame(self.scroll, fg_color=cor, height=45); f.pack(fill="x", pady=1)
        for v in valores:
            ctk.CTkLabel(f, text=str(v), text_color="#2C3E50").pack(side="left", expand=True, fill="x")
        if widgets_extras: widgets_extras(f)