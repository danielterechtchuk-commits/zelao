# Café & Código — Blog Pessoal Full-Stack

Projeto de **Blog Pessoal** com identidade visual editorial, desenvolvido com integração completa entre **Front-end**, **Back-end** e **Banco de Dados**.

## Estrutura de Pastas

```text
blog-pessoal-cafe-e-codigo/
├── app.py                 # Servidor Back-end e API REST (Python + Flask)
├── database.py            # Conexão, criação de tabelas e carga inicial (SQLite)
├── requirements.txt       # Dependências do projeto
├── README.md              # Instruções de execução
├── templates/
│   ├── index.html         # Página inicial com listagem, filtro e busca
│   ├── post.html          # Página de leitura completa do artigo
│   └── novo.html          # Área de criação de publicações com pré-visualização
└── static/
    ├── css/
    │   └── style.css      # Identidade visual e responsividade (Desktop/Mobile)
    └── js/
        └── main.js        # Consumo da API REST (fetch) e interatividade
```

## Como Executar o Projeto

1. **Extraia** esta pasta `.zip` no seu computador.
2. Abra o terminal dentro da pasta `blog-pessoal-cafe-e-codigo`.
3. Instale o Flask:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicie o servidor:
   ```bash
   python app.py
   ```
5. Abra o navegador em:
   ```text
   http://127.0.0.1:5000
   ```

> **Nota:** Na primeira execução, o arquivo de banco de dados `blog.db` é criado automaticamente com 4 publicações de exemplo prontas para navegação.
