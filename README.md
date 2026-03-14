# REPUBLIC - Sistema de Eleição Digital 🗳️

O **REPUBLIC** é um ecossistema completo, seguro e modular para gestão e execução de eleições digitais em ambientes educacionais. Desenvolvido em Python, ele foi projetado para rodar de forma offline e descentralizada, garantindo a integridade dos votos e facilitando a logística em dias de eleição com múltiplas seções eleitorais (salas).



## 🚀 Principais Funcionalidades

O sistema é dividido em dois módulos independentes:

### 1. Painel de Gestão (`main_gestao.py`)
O "Back-Office" do coordenador da eleição.
* **Gestão de Turmas e Candidatos:** Cadastro rápido com suporte a fotos dinâmicas de perfil (fallback automático para imagem padrão `default.png`).
* **Apuração Segura (Idempotente):** Consolidação de votos através da importação de arquivos `.db` via pendrive. O sistema reconhece a origem de cada arquivo, impedindo a duplicação de votos caso o mesmo pendrive seja lido duas vezes.
* **Dashboard Visual:** Geração instantânea de gráficos de barras em proporção direta para visualizar o ranking de cada turma em tempo real.
* **Controle Total:** Capacidade de zerar a apuração global de forma segura para realizar testes de estresse antes do dia oficial.

### 2. Urna Eletrônica (`main_urna.py`)
A "Frente de Caixa" focada na experiência do eleitor.
* **Interface Intuitiva:** Sistema de seleção rápida com scroll e filtro de busca para suportar dezenas de turmas sem quebrar o layout.
* **Feedback Multissensorial:** Teclado numérico interativo com sons de clique (bip) e som clássico de encerramento da votação.
* **Modo Quiosque:** Roda em tela cheia para evitar que o eleitor feche o programa acidentalmente ou acesse outras áreas do computador.
* **Persistência Local:** Grava os votos em um banco SQLite local, pronto para ser extraído via pendrive ao fim do dia.

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python 3.x
* **Interface Gráfica:** CustomTkinter (Design moderno e responsivo) / Pillow (Processamento de imagens)
* **Banco de Dados:** SQLite3 (Leve, embutido e ideal para transporte de dados)
* **Áudio:** Winsound (Nativo do Windows)

## 📁 Estrutura do Projeto

```text
REPUBLIC/
├── assets/
│   └── fotos_candidatos/  # Armazena as fotos e o default.png obrigatório
├── core/
│   ├── database.py        # Motor do SQLite
│   └── election_service.py# Lógica de negócio e consolidação de votos
├── data/                  # Onde os arquivos urna.db são gerados
├── ui/
│   ├── components.py      # Componentes visuais reaproveitáveis (TabelaZebra)
│   ├── gestao_view.py     # Telas do painel administrativo
│   └── urna_view.py       # Interface de votação
├── main_gestao.py         # Inicializador da Gestão
├── main_urna.py           # Inicializador da Urna
└── gerar_teste.py         # Script para estressar o banco com votos falsos

⚙️ Como Instalar e Rodar
1. Clone o repositório:

git clone [https://github.com/SEU_USUARIO/REPUBLIC.git](https://github.com/SEU_USUARIO/REPUBLIC.git)
cd REPUBLIC


2. Crie e ative um ambiente virtual:
python -m venv env
# No Windows:
env\Scripts\activate

3. Instale as dependências:
pip install -r requirements.txt

4. Execute os módulos:
# Para preparar a eleição e apurar:
python main_gestao.py

# Para abrir o terminal de votação nas salas:
python main_urna.py