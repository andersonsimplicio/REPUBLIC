import os, shutil, sqlite3

class ElectionService:
    def __init__(self, db_manager):
        self.db = db_manager

    def cadastrar_turma(self, nome):
        return self.db.executar("INSERT INTO turmas (nome_turma) VALUES (?)", (nome.upper(),))

    def listar_turmas(self):
        return self.db.buscar("SELECT * FROM turmas ORDER BY nome_turma")

    def excluir_turma(self, id_t):
        return self.db.executar("DELETE FROM turmas WHERE id = ?", (id_t,))

    def cadastrar_candidato(self, nome, numero, turma, foto_origem, pasta_destino):
        foto_final = "default.png"
        if foto_origem and os.path.exists(foto_origem):
            ext = os.path.splitext(foto_origem)[1]
            foto_final = f"{numero}_{turma.replace('.','_')}{ext}"
            shutil.copy(foto_origem, os.path.join(pasta_destino, foto_final))
        
        return self.db.executar("INSERT INTO candidatos (nome, numero, turma, foto_path) VALUES (?,?,?,?)",
                                (nome.upper(), numero, turma, foto_final))

   

    def registrar_voto(self, num, turma):
        return self.db.executar("INSERT INTO votos (voto_numero, turma_voto) VALUES (?,?)", (num, turma))

    def obter_apuracao_geral(self):
        return self.db.buscar("SELECT nome_turma, (SELECT COUNT(*) FROM votos WHERE turma_voto=nome_turma) as total_votos FROM turmas")

    def obter_ranking_turma(self, turma):
        return self.db.buscar("SELECT c.nome, c.numero, COUNT(v.id) as total FROM candidatos c LEFT JOIN votos v ON c.numero=v.voto_numero AND c.turma=v.turma_voto WHERE c.turma=? GROUP BY c.id ORDER BY total DESC", (turma,))

    def importar_dados_externos(self, caminho):
        try:
            conn_ext = sqlite3.connect(caminho)
            votos = conn_ext.execute("SELECT voto_numero, turma_voto, data_hora FROM votos").fetchall()
            conn_ext.close()
            for v in votos: self.db.executar("INSERT INTO votos (voto_numero, turma_voto, data_hora) VALUES (?,?,?)", v)
            return len(votos)
        except: return 0
    
    def listar_candidatos_por_turma(self, turma):
        """Retorna todos os candidatos cadastrados em uma turma específica."""
        query = "SELECT * FROM candidatos WHERE turma = ? ORDER BY nome"
        return self.db.buscar(query, (turma,))

    def validar_voto(self, num, turma):
        return self.db.buscar_unico("SELECT nome, foto_path FROM candidatos WHERE numero=? AND turma=?", (num, turma))