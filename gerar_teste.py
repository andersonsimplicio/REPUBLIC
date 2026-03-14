import sqlite3
import random
import os

def gerar_massa_de_teste():
    # --- 1. CONFIGURAÇÃO DE PASTAS ---
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    pendrives_dir = os.path.join(data_dir, "pendrives_teste") 
    
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(pendrives_dir, exist_ok=True)

    # --- 2. PREPARAR O BANCO MESTRE ---
    db_mestre = os.path.join(data_dir, "urna.db")
    conn_mestre = sqlite3.connect(db_mestre)
    cursor = conn_mestre.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS turmas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome_turma TEXT UNIQUE NOT NULL)")
    cursor.execute("CREATE TABLE IF NOT EXISTS candidatos (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, numero TEXT NOT NULL, turma TEXT NOT NULL, foto_path TEXT, UNIQUE(numero, turma))")
    cursor.execute("CREATE TABLE IF NOT EXISTS votos (id INTEGER PRIMARY KEY AUTOINCREMENT, voto_numero TEXT NOT NULL, turma_voto TEXT NOT NULL, data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
    
    cursor.execute("DELETE FROM turmas")
    cursor.execute("DELETE FROM candidatos")
    cursor.execute("DELETE FROM votos") 
    cursor.execute("DELETE FROM sqlite_sequence")

    print("🏫 Criando 1 turma de teste e cadastrando candidatos no Banco Mestre...")
    
    # AGORA É APENAS UMA TURMA
    turma_unica = "3.3"

    cursor.execute("INSERT INTO turmas (nome_turma) VALUES (?)", (turma_unica,))
    
    # Cadastrando os dois candidatos na mesma turma
    cursor.execute("INSERT INTO candidatos (nome, numero, turma, foto_path) VALUES (?, ?, ?, ?)",
                   ("Alice", "01", turma_unica, "01_3_3.png"))
    cursor.execute("INSERT INTO candidatos (nome, numero, turma, foto_path) VALUES (?, ?, ?, ?)",
                   ("BOB", "02", turma_unica, "02_3_3.png"))

    conn_mestre.commit()
    conn_mestre.close()

    # --- 3. CRIAR OS ARQUIVOS DAS URNAS (Os falsos Pendrives) ---
    qtd_urnas = 5
    votos_por_urna = 100 # 5 urnas * 100 votos = 500 votos totais
    
    opcoes_voto = ["01", "01", "01", "02", "02", "BRANCO", "NULO"]

    print(f"\n💾 Gerando {qtd_urnas} arquivos de urnas com {votos_por_urna} votos cada para a {turma_unica}...")

    for i in range(1, qtd_urnas + 1):
        db_pendrive = os.path.join(pendrives_dir, f"urna_sala_{i}.db")
        
        if os.path.exists(db_pendrive):
            os.remove(db_pendrive)
            
        conn_pen = sqlite3.connect(db_pendrive)
        cursor_pen = conn_pen.cursor()
        
        cursor_pen.execute("CREATE TABLE IF NOT EXISTS votos (id INTEGER PRIMARY KEY AUTOINCREMENT, voto_numero TEXT NOT NULL, turma_voto TEXT NOT NULL, data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
        
        for _ in range(votos_por_urna):
            voto_sorteado = random.choice(opcoes_voto)
            # Direcionando todos os votos apenas para a turma_unica
            cursor_pen.execute("INSERT INTO votos (voto_numero, turma_voto) VALUES (?, ?)", (voto_sorteado, turma_unica))
            
        conn_pen.commit()
        conn_pen.close()
        print(f"   -> Pendrive virtual criado: data/pendrives_teste/urna_sala_{i}.db")

    print("\n✅ Sucesso! Massa de teste gerada.")

if __name__ == "__main__":
    gerar_massa_de_teste()