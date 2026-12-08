import sqlite3
from datetime import datetime

DB_NAME = "blog.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            author TEXT NOT NULL,
            summary TEXT NOT NULL,
            content TEXT NOT NULL,
            cover_url TEXT,
            reading_time INTEGER DEFAULT 4,
            created_at TEXT NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM posts")
    count = cursor.fetchone()[0]

    if count == 0:
        seed_posts = [
            (
                "Como organizar sua rotina de estudos em desenvolvimento web sem burnout",
                "Dicas",
                "Helena Vasconcelos",
                "Estratégias práticas para equilibrar teoria, projetos reais e descanso enquanto você evolui na programação.",
                """Aprender desenvolvimento web pode parecer uma maratona sem linha de chegada. A cada semana surge uma nova biblioteca, um novo padrão ou uma ferramenta que promete revolucionar o mercado.

O segredo para manter a constância não está em estudar oito horas seguidas aos fins de semana, mas em criar blocos curtos e intencionais de prática diária.

1. A regra dos 70/30
Dedique 30% do seu tempo para ler documentação ou assistir aulas e 70% para construir algo com as próprias mãos, mesmo que seja pequeno. Errar e depurar o próprio código fixa o conhecimento muito mais rápido do que apenas copiar exemplos.

2. Tenha um caderno de arquitetura
Antes de abrir o editor de código, desenhe no papel como o front-end conversa com o back-end e quais tabelas o banco de dados precisa ter. Clareza antes do código evita frustração.

3. Respeite o tempo de consolidação
Seu cérebro processa problemas complexos quando você se afasta da tela. Caminhar, tomar um café sem celular ou dormir bem faz parte do aprendizado técnico.""",
                "https://images.unsplash.com/photo-1499750310107-5fef28a66643?auto=format&fit=crop&w=1000&q=80",
                4,
                "05 Dez 2026"
            ),
            (
                "Guia prático: entendendo a integração entre Front-end, Back-end e Banco de Dados",
                "Tutorial",
                "Helena Vasconcelos",
                "Um mapa claro de como uma requisição sai do navegador, passa pela API REST e persiste informações com segurança.",
                """Quando criamos uma aplicação web completa, dividimos responsabilidades em três camadas principais que trabalham em harmonia.

A Camada Visual (Front-end)
É tudo aquilo que o usuário vê e interage: HTML semântico, estilização responsiva em CSS e lógica de interface em JavaScript. Quando você preenche um formulário e clica em publicar, o JavaScript captura esses dados e envia uma requisição HTTP usando a função fetch().

A Camada de Regras (Back-end)
O servidor recebe essa requisição em uma rota específica, como POST /api/posts. Aqui validamos se os campos obrigatórios foram preenchidos, calculamos metadados (como o tempo estimado de leitura) e preparamos os dados para gravação.

A Persistência (Banco de Dados)
Por fim, o back-end executa uma instrução SQL (INSERT INTO posts...) para salvar o registro permanentemente. Assim, mesmo que o servidor seja reiniciado ou outro visitante acesse o blog, os artigos continuam disponíveis.""",
                "https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=1000&q=80",
                6,
                "06 Dez 2026"
            ),
            (
                "Tipografia e cores: como dar personalidade editorial a projetos web",
                "Artigo",
                "Helena Vasconcelos",
                "Por que sair do padrão genérico de templates transforma a percepção de qualidade do seu portfólio.",
                """Muitos projetos de programação funcionam perfeitamente por baixo do capô, mas parecem genéricos na superfície. Escolher uma identidade visual coesa eleva imediatamente a experiência de quem navega.

Contraste e Hierarquia
Combinar uma fonte serifada expressiva nos títulos com uma fonte limpa e geométrica nos parágrafos cria ritmo visual e facilita a leitura longa na tela.

Paleta com Propósito
Em vez de usar branco puro (#FFFFFF) e preto absoluto (#000000), tons levemente aquecidos — como papel creme e marrom profundo — reduzem o cansaço visual e trazem acolhimento ao leitor.""",
                "https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?auto=format&fit=crop&w=1000&q=80",
                3,
                "07 Dez 2026"
            ),
            (
                "Tendências da Web Moderna: aplicações leves e foco em acessibilidade",
                "Notícias",
                "Helena Vasconcelos",
                "O movimento de retorno à web rápida, semântica e acessível em qualquer dispositivo.",
                """Nos últimos anos, a comunidade de desenvolvimento redescobriu o valor de arquiteturas enxutas. Interfaces rápidas, que carregam instantaneamente em conexões móveis e respeitam leitores de tela, tornaram-se prioridade.

Investir em HTML semântico, contraste adequado e layouts adaptáveis com CSS Grid e Flexbox garante que qualquer pessoa consiga consumir seu conteúdo com conforto, seja no celular ou em um monitor ultrawide.""",
                "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?auto=format&fit=crop&w=1000&q=80",
                5,
                "08 Dez 2026"
            )
        ]

        cursor.executemany("""
            INSERT INTO posts (title, category, author, summary, content, cover_url, reading_time, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, seed_posts)

    conn.commit()
    conn.close()
