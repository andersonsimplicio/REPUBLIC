import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_path):
        self.db_path = os.path.abspath(db_path)
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self.inicializar_tabelas()

    def _conectar(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def inicializar_tabelas(self):
        queries = [
            "CREATE TABLE IF NOT EXISTS turmas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome_turma TEXT UNIQUE NOT NULL)",
            "CREATE TABLE IF NOT EXISTS candidatos (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, numero TEXT NOT NULL, turma TEXT NOT NULL, foto_path TEXT, UNIQUE(numero, turma))",
            "CREATE TABLE IF NOT EXISTS votos (id INTEGER PRIMARY KEY AUTOINCREMENT, voto_numero TEXT NOT NULL, turma_voto TEXT NOT NULL, data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
        ]
        with self._conectar() as conn:
            for q in queries: conn.execute(q)

    def executar(self, query, params=()):
        try:
            with self._conectar() as conn:
                conn.execute(query, params)
                return True
        except: return False

    def buscar(self, query, params=()):
        with self._conectar() as conn:
            return [dict(row) for row in conn.execute(query, params).fetchall()]

    def buscar_unico(self, query, params=()):
        res = self.buscar(query, params)
        return res[0] if res else None