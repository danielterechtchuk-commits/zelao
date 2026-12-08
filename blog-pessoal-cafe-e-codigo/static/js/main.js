// Utilitário para escapar HTML e evitar XSS
function escapeHTML(str) {
    if (!str) return "";
    return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

// --- LÓGICA DA PÁGINA INICIAL ---
async function initHomePage() {
    const grid = document.getElementById("posts-grid");
    if (!grid) return;

    let currentCategory = "Todos";
    let currentSearch = "";

    async function loadPosts() {
        grid.innerHTML = `<div class="empty-state">Carregando publicações...</div>`;
        const params = new URLSearchParams();
        if (currentCategory !== "Todos") params.append("category", currentCategory);
        if (currentSearch) params.append("search", currentSearch);

        try {
            const response = await fetch(`/api/posts?${params.toString()}`);
            const posts = await response.json();

            if (!posts.length) {
                grid.innerHTML = `
                    <div class="empty-state">
                        <h3>Nenhum artigo encontrado</h3>
                        <p style="margin: 0.5rem 0 1.25rem;">Tente outro filtro ou publique o primeiro artigo sobre esse assunto.</p>
                        <a href="/novo" class="btn btn-primary">+ Criar Publicação</a>
                    </div>
                `;
                return;
            }

            grid.innerHTML = posts.map(post => `
                <article class="post-card">
                    <a href="/artigo/${post.id}">
                        <img class="card-cover" src="${escapeHTML(post.cover_url)}" alt="${escapeHTML(post.title)}" loading="lazy">
                    </a>
                    <div class="card-body">
                        <div class="card-meta">
                            <span class="badge">${escapeHTML(post.category)}</span>
                            <span>${escapeHTML(post.created_at)} · ${post.reading_time} min</span>
                        </div>
                        <h3 class="card-title">
                            <a href="/artigo/${post.id}">${escapeHTML(post.title)}</a>
                        </h3>
                        <p class="card-summary">${escapeHTML(post.summary)}</p>
                        <div class="card-footer">
                            <span class="author-name">Por ${escapeHTML(post.author)}</span>
                            <a href="/artigo/${post.id}" class="read-more">Ler artigo →</a>
                        </div>
                    </div>
                </article>
            `).join("");
        } catch (err) {
            grid.innerHTML = `<div class="empty-state">Erro ao carregar artigos do servidor.</div>`;
        }
    }

    // Filtro por categoria
    document.querySelectorAll(".pill").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll(".pill").forEach(b => b.classList.remove("active"));
            btn.classList.add("active");
            currentCategory = btn.dataset.category;
            loadPosts();
        });
    });

    // Busca em tempo real
    const searchInput = document.getElementById("search-input");
    if (searchInput) {
        let timer;
        searchInput.addEventListener("input", (e) => {
            clearTimeout(timer);
            timer = setTimeout(() => {
                currentSearch = e.target.value.trim();
                loadPosts();
            }, 250);
        });
    }

    loadPosts();
}

// --- LÓGICA DA PÁGINA DE LEITURA DO ARTIGO ---
async function initArticlePage() {
    const container = document.getElementById("article-container");
    if (!container) return;

    const postId = container.dataset.postId;

    try {
        const response = await fetch(`/api/posts/${postId}`);
        if (!response.ok) {
            container.innerHTML = `
                <div class="empty-state">
                    <h2>Artigo não encontrado</h2>
                    <p style="margin: 0.75rem 0 1.5rem;">A publicação que você procura pode ter sido removida.</p>
                    <a href="/" class="btn btn-primary">Voltar para o início</a>
                </div>
            `;
            return;
        }

        const post = await response.json();
        document.title = `${post.title} — Café & Código`;

        const paragraphs = post.content
            .split(/\n+/)
            .filter(p => p.trim() !== "")
            .map(p => `<p>${escapeHTML(p)}</p>`)
            .join("");

        container.innerHTML = `
            <div class="article-top-bar">
                <a href="/" class="btn btn-outline">← Voltar aos artigos</a>
                <button id="delete-post-btn" class="btn btn-danger">Excluir publicação</button>
            </div>
            <header class="article-header">
                <span class="badge">${escapeHTML(post.category)}</span>
                <h1>${escapeHTML(post.title)}</h1>
                <div class="article-info">
                    <span>✍️ Por <strong>${escapeHTML(post.author)}</strong></span>
                    <span>📅 ${escapeHTML(post.created_at)}</span>
                    <span>⏱️ ${post.reading_time} min de leitura</span>
                </div>
            </header>
            <img class="article-cover" src="${escapeHTML(post.cover_url)}" alt="${escapeHTML(post.title)}">
            <p class="article-lead">${escapeHTML(post.summary)}</p>
            <div class="article-content">
                ${paragraphs}
            </div>
        `;

        document.getElementById("delete-post-btn").addEventListener("click", async () => {
            if (!confirm("Tem certeza que deseja excluir esta publicação?")) return;
            const delRes = await fetch(`/api/posts/${postId}`, { method: "DELETE" });
            if (delRes.ok) {
                window.location.href = "/";
            }
        });
    } catch (err) {
        container.innerHTML = `<div class="empty-state">Não foi possível carregar o artigo.</div>`;
    }
}

// --- LÓGICA DO FORMULÁRIO DE CRIAÇÃO ---
function initCreateForm() {
    const form = document.getElementById("create-post-form");
    if (!form) return;

    const titleInput = document.getElementById("title");
    const categoryInput = document.getElementById("category");
    const authorInput = document.getElementById("author");
    const summaryInput = document.getElementById("summary");
    const coverInput = document.getElementById("cover_url");
    const contentInput = document.getElementById("content");
    const alertBox = document.getElementById("form-alert");

    // Pré-visualização ao vivo
    const prevTitle = document.getElementById("preview-title");
    const prevCategory = document.getElementById("preview-category");
    const prevAuthor = document.getElementById("preview-author");
    const prevSummary = document.getElementById("preview-summary");
    const prevCover = document.getElementById("preview-cover");

    const defaultImg = "https://images.unsplash.com/photo-1486312338219-ce68d2c6f44d?auto=format&fit=crop&w=1000&q=80";

    function updatePreview() {
        prevTitle.textContent = titleInput.value.trim() || "O título do seu artigo aparecerá aqui";
        prevCategory.textContent = categoryInput.value;
        prevAuthor.textContent = `Por ${authorInput.value.trim() || "Autor do Blog"}`;
        prevSummary.textContent = summaryInput.value.trim() || "O resumo da sua publicação será exibido no cartão da página inicial...";
        prevCover.src = coverInput.value.trim() || defaultImg;
    }

    [titleInput, categoryInput, authorInput, summaryInput, coverInput].forEach(el => {
        el.addEventListener("input", updatePreview);
    });

    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        alertBox.className = "alert";
        alertBox.textContent = "";

        const payload = {
            title: titleInput.value.trim(),
            category: categoryInput.value,
            author: authorInput.value.trim() || "Autor do Blog",
            summary: summaryInput.value.trim(),
            cover_url: coverInput.value.trim(),
            content: contentInput.value.trim()
        };

        try {
            const response = await fetch("/api/posts", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            const data = await response.json();

            if (!response.ok) {
                alertBox.className = "alert error";
                alertBox.textContent = data.error || "Erro ao publicar artigo.";
                return;
            }

            alertBox.className = "alert success";
            alertBox.textContent = "Artigo publicado com sucesso! Redirecionando...";
            setTimeout(() => {
                window.location.href = `/artigo/${data.id}`;
            }, 900);
        } catch (err) {
            alertBox.className = "alert error";
            alertBox.textContent = "Falha na comunicação com o servidor.";
        }
    });
}

document.addEventListener("DOMContentLoaded", () => {
    initHomePage();
    initArticlePage();
    initCreateForm();
});
