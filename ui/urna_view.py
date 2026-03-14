import customtkinter as ctk
import os, winsound
from PIL import Image

class UrnaView(ctk.CTkFrame):
    def __init__(self, master, service):
        super().__init__(master)
        self.service = service
        self.numero_digitado = ""; self.turma_ativa = None; self.img_candidato = None
        self.FOTOS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "fotos_candidatos")
        self.CAMINHO_DEFAULT = os.path.join(self.FOTOS_DIR, "default.png")
        self.tela_selecao_turma()

    def tela_selecao_turma(self):
        for w in self.winfo_children(): w.destroy()
        ctk.CTkLabel(self, text="SELECIONE SUA TURMA", font=("Arial", 24)).pack(pady=20)
        scroll = ctk.CTkScrollableFrame(self, width=600, height=400); scroll.pack(expand=True)
        for i, t in enumerate(self.service.listar_turmas()):
            n = t['nome_turma']
            ctk.CTkButton(scroll, text=n, width=150, height=60, command=lambda x=n: self.iniciar_voto(x)).grid(row=i//3, column=i%3, padx=10, pady=10)

    def iniciar_voto(self, turma):
        self.turma_ativa = turma; self.numero_digitado = ""; self.render_urna()

    def render_urna(self):
        for w in self.winfo_children(): w.destroy()
        self.lbl_num = ctk.CTkLabel(self, text="", font=("Arial", 80)); self.lbl_num.pack(pady=20)
        self.lbl_nome = ctk.CTkLabel(self, text="", font=("Arial", 30)); self.lbl_nome.pack()
        self.lbl_foto = ctk.CTkLabel(self, text="AGUARDANDO...", width=200, height=250); self.lbl_foto.pack()
        
        f_teclado = ctk.CTkFrame(self); f_teclado.pack(pady=20)
        for i in range(1, 10):
            ctk.CTkButton(f_teclado, text=str(i), width=60, command=lambda x=i: self.press(str(x))).grid(row=(i-1)//3, column=(i-1)%3, padx=5, pady=5)
        ctk.CTkButton(f_teclado, text="0", width=60, command=lambda: self.press("0")).grid(row=3, column=1)
        
        f_btn = ctk.CTkFrame(self); f_btn.pack()
        ctk.CTkButton(f_btn, text="CORRIGE", fg_color="orange", command=self.corrigir).pack(side="left", padx=5)
        ctk.CTkButton(f_btn, text="CONFIRMA", fg_color="green", command=self.confirmar).pack(side="left", padx=5)

    def press(self, n):
        if len(self.numero_digitado) < 2:
            winsound.Beep(800, 100)
            self.numero_digitado += n
            self.lbl_num.configure(text=self.numero_digitado)
            if len(self.numero_digitado) == 2: self.buscar()

    def buscar(self):
        res = self.service.validar_voto(self.numero_digitado, self.turma_ativa)
        foto = res['foto_path'] if res else "default.png"
        self.lbl_nome.configure(text=res['nome'] if res else "NULO")
        path = os.path.join(self.FOTOS_DIR, foto)
        if os.path.exists(path):
            self.img_candidato = ctk.CTkImage(Image.open(path), size=(200, 250))
            self.lbl_foto.configure(image=self.img_candidato, text="")
        else: self.lbl_foto.configure(image=None, text="SEM FOTO")

    def corrigir(self):
        self.numero_digitado = ""; self.lbl_num.configure(text=""); self.lbl_nome.configure(text="")
        self.lbl_foto.configure(image=None, text="AGUARDANDO...")

    def confirmar(self):
        if self.numero_digitado:
            self.service.registrar_voto(self.numero_digitado, self.turma_ativa)
            winsound.Beep(440, 1500)
            for w in self.winfo_children(): w.destroy()
            ctk.CTkLabel(self, text="FIM", font=("Arial", 120)).pack(expand=True)
            self.after(2000, self.tela_selecao_turma)