import customtkinter as ctk
from tkinter import filedialog, messagebox
from ui.components import TabelaZebra
import os

class GestaoView(ctk.CTkFrame):
    def __init__(self, master, service):
        super().__init__(master)
        self.service = service
        self.tabview = ctk.CTkTabview(self); self.tabview.pack(fill="both", expand=True, padx=10, pady=10)
        self.setup_turmas(); self.setup_candidatos(); self.setup_apuracao()

    def setup_turmas(self):
        t = self.tabview.add("Turmas")
        f = ctk.CTkFrame(t, fg_color="transparent"); f.pack(pady=10)
        self.ent_t = ctk.CTkEntry(f, placeholder_text="Ex: 1.2"); self.ent_t.pack(side="left", padx=5)
        ctk.CTkButton(f, text="Add", command=self.add_t).pack(side="left")
        self.tab_t = TabelaZebra(t, ["ID", "TURMA", "AÇÃO"]); self.tab_t.pack(fill="both", expand=True)
        self.att_t()

    def setup_apuracao(self):
        a = self.tabview.add("Apuração")
        btn_imp = ctk.CTkButton(a, text="Importar Pendrive", fg_color="#8E44AD", command=self.importar)
        btn_imp.pack(pady=10)
        self.tab_res = TabelaZebra(a, ["TURMA", "VOTOS", "AÇÃO"]); self.tab_res.pack(fill="both", expand=True)
        self.att_res()

    def importar(self):
        c = filedialog.askopenfilename(filetypes=[("DB", "*.db")])
        if c: 
            n = self.service.importar_dados_externos(c)
            messagebox.showinfo("Sucesso", f"{n} votos importados")
            self.att_res()

       
    # --- ABA CANDIDATOS ---
    def setup_candidatos(self):
        t_cand = self.tabview.tab("Candidatos") if "Candidatos" in self.tabview._name_list else self.tabview.add("Candidatos")
        
        # Título
        ctk.CTkLabel(t_cand, text="CADASTRO DE CANDIDATOS", font=("Arial", 20, "bold")).pack(pady=10)
        
        # Frame do Formulário
        f_form = ctk.CTkFrame(t_cand, fg_color="transparent")
        f_form.pack(pady=10, padx=20, fill="x")

        # Campos de Entrada
        self.ent_nome_cand = ctk.CTkEntry(f_form, placeholder_text="Nome do Candidato", width=250)
        self.ent_nome_cand.grid(row=0, column=0, padx=5, pady=5)

        self.ent_num_cand = ctk.CTkEntry(f_form, placeholder_text="Nº (Ex: 01)", width=80)
        self.ent_num_cand.grid(row=0, column=1, padx=5, pady=5)

        # Dropdown de Turmas
        self.combo_turma = ctk.CTkOptionMenu(f_form, values=["Selecione a Turma"])
        self.combo_turma.grid(row=0, column=2, padx=5, pady=5)

        # Seleção de Foto
        self.btn_foto = ctk.CTkButton(f_form, text="📷 Selecionar Foto", fg_color="#34495E", command=self.escolher_foto)
        self.btn_foto.grid(row=1, column=0, padx=5, pady=5)

        self.lbl_status_foto = ctk.CTkLabel(f_form, text="Nenhuma foto selecionada", font=("Arial", 11))
        self.lbl_status_foto.grid(row=1, column=1, columnspan=2, sticky="w")

        # Botão Salvar
        btn_salvar = ctk.CTkButton(f_form, text="Salvar Candidato", fg_color="#27AE60", command=self.salvar_candidato)
        btn_salvar.grid(row=2, column=0, columnspan=3, pady=15, sticky="ew")

        # Tabela de Visualização (Usando o componente que criamos)
        self.tab_lista_cand = TabelaZebra(t_cand, ["Nº", "NOME", "TURMA"])
        self.tab_lista_cand.pack(pady=10, padx=20, fill="both", expand=True)

        self.caminho_foto_temp = None
        
        # Carrega os dados iniciais
        self.atualizar_combos()
        self.atualizar_lista_candidatos()

    # --- MÉTODOS AUXILIARES DA ABA CANDIDATOS ---
    def atualizar_combos(self):
        """Atualiza o menu suspenso com as turmas do banco de dados."""
        turmas = [t['nome_turma'] for t in self.service.listar_turmas()]
        if turmas:
            self.combo_turma.configure(values=turmas)
            self.combo_turma.set(turmas[0])
        else:
            self.combo_turma.configure(values=["Nenhuma turma cadastrada"])
            self.combo_turma.set("Nenhuma turma cadastrada")

    def escolher_foto(self):
        caminho = filedialog.askopenfilename(filetypes=[("Imagens", "*.jpg *.png *.jpeg")])
        if caminho:
            self.caminho_foto_temp = caminho
            self.lbl_status_foto.configure(text=os.path.basename(caminho))

    def salvar_candidato(self):
        nome = self.ent_nome_cand.get()
        num = self.ent_num_cand.get()
        turma = self.combo_turma.get()
        
        if not nome or not num or turma == "Nenhuma turma cadastrada":
            messagebox.showwarning("Aviso", "Preencha Nome, Número e certifique-se de ter uma Turma válida!")
            return

        # Caminho onde as fotos devem ser salvas
        pasta_fotos = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "fotos_candidatos")
        os.makedirs(pasta_fotos, exist_ok=True)

        sucesso = self.service.cadastrar_candidato(nome, num, turma, self.caminho_foto_temp, pasta_fotos)
        
        if sucesso:
            messagebox.showinfo("Sucesso", f"Candidato {nome} cadastrado!")
            self.limpar_campos_candidato()
            self.atualizar_lista_candidatos()
        else:
            messagebox.showerror("Erro", "Erro ao cadastrar. Verifique se esse número já existe nesta turma.")

    def limpar_campos_candidato(self):
        self.ent_nome_cand.delete(0, 'end')
        self.ent_num_cand.delete(0, 'end')
        self.caminho_foto_temp = None
        self.lbl_status_foto.configure(text="Nenhuma foto selecionada")

    def atualizar_lista_candidatos(self):
        self.tab_lista_cand.limpar()
        turmas = self.service.listar_turmas()
        
        for t in turmas:
            cands = self.service.listar_candidatos_por_turma(t['nome_turma'])
            for i, c in enumerate(cands):
                cor = "#FFFFFF" if i % 2 == 0 else "#F8F9F9"
                self.tab_lista_cand.adicionar_linha([c['numero'], c['nome'], c['turma']], cor)
    
    def abrir_grafico_turma(self, turma_nome):
        # Busca os dados do ranking
        ranking = self.service.obter_ranking_turma(turma_nome)
        
        if not ranking:
            messagebox.showinfo("Aviso", "Nenhum voto registrado para esta turma ainda.")
            return

        # Calcula o total de votos para fazer a porcentagem
        total_votos = sum(cand['total'] for cand in ranking)

        # Cria a nova Janela
        janela = ctk.CTkToplevel(self)
        janela.title(f"Apuração Visual - Turma {turma_nome}")
        janela.geometry("600x550")
        janela.attributes("-topmost", True) # Mantém a janela na frente

        # Cabeçalho
        ctk.CTkLabel(janela, text=f"RESULTADO: TURMA {turma_nome}", font=("Arial", 22, "bold")).pack(pady=15)
        ctk.CTkLabel(janela, text=f"Total de Votos Válidos e Nulos: {total_votos}", font=("Arial", 14)).pack(pady=5)

        # Container com Scroll (caso tenham muitos candidatos)
        scroll = ctk.CTkScrollableFrame(janela, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=10)

        # Desenha as barras para cada candidato
        for i, cand in enumerate(ranking):
            nome = cand['nome']
            votos = cand['total']
            pct = (votos / total_votos * 100) if total_votos > 0 else 0

            # Frame do candidato
            f_cand = ctk.CTkFrame(scroll, fg_color="transparent")
            f_cand.pack(fill="x", pady=10)

            # Texto (Nome, Votos e Porcentagem)
            texto_lbl = f"{nome} ({cand['numero']})  -  {votos} votos ({pct:.1f}%)"
            ctk.CTkLabel(f_cand, text=texto_lbl, font=("Arial", 14, "bold")).pack(anchor="w", padx=5)

            # Barra de Fundo (Cinza clara, 100% do tamanho)
            bar_bg = ctk.CTkFrame(f_cand, height=25, fg_color="#D5D8DC", corner_radius=6)
            bar_bg.pack(fill="x", pady=5, padx=5)

            # Cor dinâmica: O 1º colocado fica Verde, Brancos/Nulos ficam Cinza, o resto fica Azul
            cor_barra = "#3498DB" # Azul padrão
            if i == 0:
                cor_barra = "#27AE60" # Verde para o Vencedor
            if nome in ["VOTO EM BRANCO", "NÚMERO ERRADO / NULO", "NULO", "BRANCO"]:
                cor_barra = "#95A5A6" # Cinza para inválidos

            # Barra de Preenchimento (Colorida, tamanho proporcional)
            if pct > 0:
                bar_fg = ctk.CTkFrame(bar_bg, height=25, fg_color=cor_barra, corner_radius=6)
                # O segredo do gráfico: relwidth define a largura baseada na porcentagem!
                bar_fg.place(relx=0, rely=0, relwidth=(pct/100), relheight=1)
    
    def att_res(self):
        self.tab_res.limpar()
        for i, d in enumerate(self.service.obter_apuracao_geral()):
            cor = "#FFFFFF" if i % 2 == 0 else "#F8F9F9"
            
            # Atualizamos o botão aqui!
            self.tab_res.adicionar_linha(
                [d['nome_turma'], d['total_votos']], 
                cor, 
                lambda f, n=d['nome_turma']: ctk.CTkButton(
                    f, 
                    text="📊 Ver Gráfico", 
                    width=100, 
                    fg_color="#2980B9", 
                    hover_color="#1F618D",
                    command=lambda: self.abrir_grafico_turma(n)
                ).pack(side="right", padx=10)
            )
    
    def add_t(self):
        # 1. Tenta cadastrar a turma
        if self.service.cadastrar_turma(self.ent_t.get()): 
            self.att_t()              # 2. Atualiza a tabela de turmas
            self.atualizar_combos()   # 3. CORREÇÃO: Atualiza o menu da aba de Candidatos!
        self.ent_t.delete(0, 'end')

    def att_t(self):
        self.tab_t.limpar()
        for i, t in enumerate(self.service.listar_turmas()):
            cor = "#FFFFFF" if i%2==0 else "#F8F9F9"
            
            # CORREÇÃO: Adicionei o self.atualizar_combos() na ação do botão de excluir "X"
            self.tab_t.adicionar_linha(
                [t['id'], t['nome_turma']], 
                cor, 
                lambda f, id_t=t['id']: ctk.CTkButton(
                    f, text="excluir", fg_color="red", width=30, 
                    command=lambda: [
                        self.service.excluir_turma(id_t), 
                        self.att_t(), 
                        self.atualizar_combos() # <-- AQUI
                    ]
                ).pack(side="right", padx=10)
            )