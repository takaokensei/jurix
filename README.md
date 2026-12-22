<div align="center">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=1e40af&height=120&section=header"/>
  
  <h1>
    <img src="https://readme-typing-svg.herokuapp.com/?lines=Jurix+🏛️;Sistema+de+Consolidação+Normativa;Rastreabilidade+Jurídica+Inteligente;Legislação+Municipal+Natal/RN&font=Fira+Code&center=true&width=700&height=50&color=dc2626&vCenter=true&pause=1000&size=22" />
  </h1>
  
  <samp>PIBIC/UFRN · Sistema de Consolidação Normativa e Rastreabilidade Jurídica</samp>
  <br/><br/>
  
  <img src="https://img.shields.io/badge/Django-5.2_LTS-092E20?style=for-the-badge&logo=django&logoColor=white"/>
  <img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
  <img src="https://img.shields.io/badge/Ollama-llama3-dc2626?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/Celery-Redis-37814A?style=for-the-badge&logo=celery&logoColor=white"/>
  <img src="https://img.shields.io/badge/Vers%C3%A3o-1.2.0-1e40af?style=for-the-badge"/>
  <br/>
  <img src="https://img.shields.io/badge/Status-Protótipo_de_pesquisa-F59E0B?style=flat-square"/>
  <img src="https://img.shields.io/badge/Validação_jurídica-Pendente-6B7280?style=flat-square"/>
</div>

<br/>

O **Jurix** é um sistema de consulta à legislação municipal de Natal/RN em texto consolidado: ele ingere normas do SAPL e do Diário Oficial do Município, segmenta os dispositivos, aplica alterações e revogações em ordem cronológica e mostra de onde veio cada mudança. O público-alvo é a Procuradoria-Geral do Município (PGM), e a regra central é *fail-closed*: nenhum dispositivo aparece como vigente sem validação humana da cadeia de alterações.

**Try the public search demo.** Search for "Art. 1" in excerpts of Natal Municipal Law 258/2024 and inspect the matching passage and article reference. The full application adds semantic retrieval and links citations to the source PDF. [Open the demo](https://takaokensei.github.io/takaokensei/?lang=en#jurix).

> [!IMPORTANT]
> **Protótipo de pesquisa, sem declaração de prontidão para produção.** Extração técnica, OCR e respostas do assistente **não** equivalem a revisão jurídica. Veja [`> project_status`](#-project_status).

<div align="center">

**[Começar](#-quick_start)** · **[Estrutura](#-project_structure)** · **[Testes](#-development_workflow)** · **[API](#-api_endpoints)** · **[Status](#-project_status)** · **[Documentação](#-documentation)**

</div>

<br/>

## `> system.overview()`

```python
class Jurix:
    def __init__(self):
        self.name = "Jurix"
        self.tagline = "Sistema de Consolidação Normativa e Rastreabilidade Jurídica Inteligente"
        self.scope = "Legislação Municipal de Natal/RN"
        self.audience = "Procuradoria-Geral do Município (PGM)"
        self.institution = "UFRN"
        self.program = "PIBIC"
        self.python_version = "3.12+"
    
    def architecture(self):
        return {
            "backend": "Django 5.2 LTS",
            "database": "PostgreSQL 16 + pgvector",
            "ai_engine": "Ollama (llama3 + nomic-embed-text, via host)",
            "task_queue": "Celery + Redis",
            "frontend": "Django Templates + HTMX + JavaScript modular",
            "deployment": "Docker Compose (Windows via WSL 2)"
        }
    
    def capabilities(self):
        return [
            {"feature": "Consolidação Normativa (fail-closed)", "icon": "📋"},
            {"feature": "Rastreabilidade Jurídica", "icon": "🔍"},
            {"feature": "Ingestão Automatizada (SAPL + DOM Natal)", "icon": "📥"},
            {"feature": "OCR + Extração de referências", "icon": "🧠"},
            {"feature": "Vetorização Semântica", "icon": "🎯"},
            {"feature": "Assistente RAG", "icon": "💬"}
        ]
    
    def differentiators(self):
        return [
            "Integração SAPL e Diário Oficial de Natal: clientes HTTP dedicados",
            "Motor determinístico: REVOGA, ALTERA, ADICIONA e SUBSTITUI em ordem cronológica",
            "pgvector: busca híbrida (vetorial + léxica) em legislação",
            "Ollama Local: IA sem dependência obrigatória de APIs externas",
            "Celery Pipeline: processamento assíncrono de PDFs",
            "Docker-first: ambiente reproduzível com perfis separados (dev, QA, produção)"
        ]
```

<br/>

## `> tech_stack`

<div align="center">
  <img src="https://skillicons.dev/icons?i=python,django,postgres,docker,redis,git&theme=dark&perline=6" />
</div>

<table align="center">
<tr>
<td align="center" width="33%">
<strong>🎯 Backend &amp; Database</strong><br/><br/>
<img src="https://img.shields.io/badge/Django-5.2_LTS-092E20?style=flat-square&logo=django"/>
<img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat-square&logo=postgresql"/>
<img src="https://img.shields.io/badge/pgvector-Semantic_Search-6DB33F?style=flat-square"/>
<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python"/>
</td>
<td align="center" width="33%">
<strong>🤖 AI &amp; Processing</strong><br/><br/>
<img src="https://img.shields.io/badge/Ollama-llama3-dc2626?style=flat-square"/>
<img src="https://img.shields.io/badge/Tesseract-OCR-88C0D0?style=flat-square"/>
<img src="https://img.shields.io/badge/PyMuPDF-Parser-E92063?style=flat-square"/>
</td>
<td align="center" width="33%">
<strong>⚡ Infrastructure</strong><br/><br/>
<img src="https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker"/>
<img src="https://img.shields.io/badge/Celery-Workers-37814A?style=flat-square&logo=celery"/>
<img src="https://img.shields.io/badge/Redis-Queue-DC382D?style=flat-square&logo=redis"/>
<img src="https://img.shields.io/badge/HTMX-Frontend-3D72D7?style=flat-square"/>
</td>
</tr>
</table>

<br/>

## `> architecture_flow`

<div align="center">

```mermaid
graph TD
    A[🌐 SAPL API<br/>Câmara Municipal] -->|Metadata + PDF URLs| B{📥 Ingestion Client}
    A2[📰 Diário Oficial<br/>de Natal] -->|Atos publicados| B
    B -->|Download PDFs| C[(📂 Storage Layer)]
    C -->|Queue Tasks| D{⚙️ Celery Workers}
    
    D -->|OCR| E[📄 Text Extraction]
    D -->|NER| F[🧠 Referências e eventos]
    D -->|LLM| G[🤖 Ollama Analysis]
    
    E --> H[(🗄️ PostgreSQL)]
    F --> H
    G --> H
    
    H -->|pgvector| I[🎯 Semantic Index]
    I --> J[🔍 Search API]
    J --> K[📱 Django Frontend]
    
    subgraph "Docker Compose Stack"
    B
    D
    H
    L[🔴 Redis]
    end
    
    D --> L
    G -.->|HTTP| M[🤖 Ollama no host]
    
    style A fill:#1e40af,stroke:#dc2626,stroke-width:2px,color:#fff
    style A2 fill:#1e40af,stroke:#dc2626,stroke-width:2px,color:#fff
    style B fill:#dc2626,stroke:#1e40af,stroke-width:2px,color:#fff
    style D fill:#059669,stroke:#1e40af,stroke-width:2px,color:#fff
    style H fill:#4169E1,stroke:#1e40af,stroke-width:2px,color:#fff
    style K fill:#8B5CF6,stroke:#1e40af,stroke-width:2px,color:#fff
```

</div>

<br/>

## `> quick_start`

### Pré-requisitos

<table align="center">
<tr>
<td align="center">
<img src="https://img.shields.io/badge/Docker-Desktop-2496ED?style=flat-square&logo=docker&logoColor=white"/><br/>
<samp>Docker Desktop (+ WSL 2 no Windows)</samp>
</td>
<td align="center">
<img src="https://img.shields.io/badge/Ollama-Running-dc2626?style=flat-square"/><br/>
<samp>Ollama com llama3 (opcional para subir)</samp>
</td>
<td align="center">
<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white"/><br/>
<samp>Python 3.12+ (só para dev local)</samp>
</td>
<td align="center">
<img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?style=flat-square&logo=postgresql&logoColor=white"/><br/>
<samp>Provido via Docker</samp>
</td>
</tr>
</table>

```bash
git clone https://github.com/takaokensei/jurix.git
cd jurix
```

O repositório tem quatro arquivos Compose. Use um dos dois primeiros caminhos abaixo:

| Arquivo | Para quê | Porta web |
|---|---|---|
| `docker-compose.audit.yml` | Perfil **QA isolado** (banco, Redis e volumes próprios; não lê o `.env`) | `8287` |
| `docker-compose.yml` + `docker-compose.dev.yml` | **Desenvolvimento** com código montado e `runserver` | `8000` |
| `docker-compose.yml` | Stack base (web com Gunicorn, worker, beat, db, redis) | `8000` |
| `docker-compose.prod.yml` | Produção (ver [`docs/deployment-compose.md`](docs/deployment-compose.md)) | `8000` |

### Opção A: perfil QA isolado (recomendado para explorar)

No PowerShell, a partir da raiz do repositório:

```powershell
# Identidade visível do build QA (não são credenciais)
$env:JURIX_BUILD_VERSION = 'local-qa'
$env:JURIX_BUILD_REVISION = (git rev-parse --short HEAD).Trim()

docker compose -p jurix-normative-qa -f docker-compose.audit.yml up -d --build db redis web worker
docker compose -p jurix-normative-qa -f docker-compose.audit.yml exec -T web python manage.py migrate --noinput
docker compose -p jurix-normative-qa -f docker-compose.audit.yml ps

# Verificações
Invoke-WebRequest http://127.0.0.1:8287/api/v1/health/ready/   # bash: curl http://127.0.0.1:8287/api/v1/health/ready/
docker compose -p jurix-normative-qa -f docker-compose.audit.yml exec -T worker celery -A config inspect ping --timeout=5
```

- **Assistente:** `http://127.0.0.1:8287/assistente/?new=1` (escolha **Acervo documental (em revisão)** para pesquisar PDFs candidatos)
- **Demonstração de relações da LC 258/2024:** `http://127.0.0.1:8287/explorar/demo-consolidacao/`

O endpoint de prontidão deve confirmar banco, pgvector, Redis e migrations; Ollama e corpus podem aparecer como `skipped`. O `pong` do worker confirma que o processo responde, não que uma tarefa terminou. Um QA recém-criado **não contém PDFs**: os documentos locais não são publicados com o repositório. Para parar sem apagar os volumes:

```powershell
docker compose -p jurix-normative-qa -f docker-compose.audit.yml stop
```

> [!WARNING]
> Não aponte o perfil QA para um banco de produto e não copie valores do seu `.env` para ele. Os relacionamentos da demonstração não são conclusões jurídicas.

### Opção B: desenvolvimento (código montado)

```bash
cp .env.example .env    # PowerShell: Copy-Item .env.example .env
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
docker compose -f docker-compose.yml -f docker-compose.dev.yml exec web python manage.py migrate --noinput
```

Abra `http://localhost:8000/` (redireciona para `/assistente/`). Nesse modo o Redis fica exposto no host em `16379` (variável `REDIS_PORT`) e o PostgreSQL em `5432` (`POSTGRES_PORT`).

### Ollama no host

O assistente usa o Ollama rodando fora dos containers, acessado por `host.docker.internal:11434`.

```powershell
winget install Ollama.Ollama          # 1. Instale (se ainda não tiver)
ollama pull llama3                    # 2. Modelo de geração
ollama pull nomic-embed-text          # 3. Modelo de embeddings (OLLAMA_EMBEDDING_MODEL)

$env:OLLAMA_HOST = "0.0.0.0"          # 4. Aceite conexões vindas do Docker
ollama serve

curl http://localhost:11434/api/version   # 5. Teste
```

<br/>

## `> project_structure`

```
jurix/
│
├── 🐳 docker/
│   ├── Dockerfile                  # Python 3.12-slim + Tesseract (por) + Poppler; Gunicorn gthread
│   ├── entrypoint.runtime.sh       # Normaliza o volume de dados e reduz privilégios
│   └── entrypoint.prod.sh
│
├── ⚙️ config/
│   ├── settings.py                 # Configurações Django (Database, Redis, Ollama, Celery, segurança)
│   ├── settings_normative_qa.py    # Settings do perfil QA (host)
│   ├── settings_normative_container_qa.py  # Settings do perfil QA (container)
│   ├── urls.py                     # Roteamento global (/assistente/, /normas/, /api/v1/, /admin/)
│   ├── celery.py                   # Configuração do Celery worker/broker
│   └── wsgi.py                     # Entrypoint WSGI (Gunicorn)
│
├── 📦 src/
│   ├── apps/
│   │   ├── core/                   # Modelos base, templates globais e assets estáticos (CSS/JS)
│   │   ├── legislation/            # Domínio jurídico: Norma, Dispositivo, views, API REST, chat
│   │   ├── ingestion/              # Tasks Celery: download, OCR, segmentação, NER, consolidação
│   │   └── operations/             # Monitoramento operacional e saúde do worker
│   │
│   ├── clients/
│   │   ├── sapl/                   # Cliente HTTP do SAPL (normas, matérias, download)
│   │   └── dom_natal/              # Cliente do Diário Oficial de Natal
│   │
│   ├── processing/                 # Parser jurídico, NER, consolidation_engine.py, RAG e grounding
│   ├── llm_engine/
│   │   └── ollama_service.py       # Embeddings e geração via Ollama
│   ├── observability/              # Logging estruturado, métricas e tracing
│   └── tests/                      # Suíte Python (pytest)
│
├── 🧪 tests/js/                    # Suíte JavaScript (node --test) e smokes de navegador
├── 🛠️ scripts/                     # Gates de contrato (validate_*_contract.py) e auditorias
├── 📚 docs/                        # Contratos ativos, MVP, backlog (índice em docs/README.md)
├── 📈 benchmarks/                  # Casos de benchmark de RAG e corpus municipal
├── 🚀 deploy/                      # Observabilidade de produção
│
├── 🔐 .env.example                 # Variáveis de ambiente de referência (dev)
├── 🔐 .env.production.example      # Variáveis de ambiente de referência (produção)
├── 🐳 docker-compose.yml           # Stack base: web, worker, beat, db, redis
├── 🐳 docker-compose.dev.yml       # Override de desenvolvimento (runserver + código montado)
├── 🐳 docker-compose.audit.yml     # Perfil QA isolado (porta 8287)
├── 🐳 docker-compose.prod.yml      # Stack de produção
├── 📜 pyproject.toml               # Metadados e configuração do Ruff/pytest
├── 📦 requirements.txt             # Dependências da aplicação e de qualidade
├── 🤖 AGENTS.md · STATE.md         # Guia para agentes e estado real dos subsistemas
├── 🤝 CONTRIBUTING.md
├── 📝 manage.py                    # Django CLI
└── 📄 LICENSE                      # Licença MIT
```

Dados locais (PDFs baixados, anexos, logs) ficam em `data/`, que não é versionado.

<br/>

## `> development_workflow`

### Testes no container QA

Os testes não entram na imagem de runtime, então o checkout é montado como volume:

```powershell
$workspacePath = (Get-Location).Path
docker compose -p jurix-normative-qa -f docker-compose.audit.yml run --rm --no-deps --volume "${workspacePath}:/workspace:ro" --workdir /workspace web python -m pytest -p no:cacheprovider -q src/tests/
```

### Ambiente Python local (alternativa)

As dependências estão em `requirements.txt` (o `pyproject.toml` configura ferramentas, mas não declara as dependências de runtime). Sem Docker ativo, a suíte roda com SQLite (`USE_SQLITE=True`):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

$env:DJANGO_SETTINGS_MODULE = "config.settings"
$env:DJANGO_SECRET_KEY = "test-secret-key-for-ci"
$env:DEBUG = "False"
$env:JURIX_SINGLE_HOST = "True"
$env:USE_SQLITE = "True"
python manage.py collectstatic --noinput
python -m pytest src/tests/ -q -p no:cacheprovider --tb=short
```

### Comandos de validação

```bash
python scripts/validate_documentation_contract.py
python scripts/validate_release_contract.py
python scripts/validate_staging_contract.py
python manage.py check
python manage.py makemigrations --check --dry-run
ruff check <arquivos_tocados>
node --test --test-concurrency=1 tests/js/<arquivo>.test.mjs
```

### Comandos úteis

```bash
# Logs do perfil QA
docker compose -p jurix-normative-qa -f docker-compose.audit.yml logs --tail 100 web worker

# Filas do worker
docker compose -p jurix-normative-qa -f docker-compose.audit.yml exec -T worker celery -A config inspect active_queues
```

Antes de mexer no código, leia [`CONTRIBUTING.md`](CONTRIBUTING.md) e [`AGENTS.md`](AGENTS.md): mudanças que tocam identidade normativa, alterações, revogações ou vigência precisam preservar a proveniência da fonte e não podem transformar um candidato automático em conclusão jurídica.

<br/>

## `> key_features`

<table align="center">
<tr>
<td align="center" width="20%">
<strong>📋 Consolidação</strong><br/><br/>
<samp>
Motor determinístico que aplica <strong>revogações, alterações, acréscimos e substituições</strong> em ordem cronológica, com política <em>fail-closed</em>.
</samp>
</td>
<td align="center" width="20%">
<strong>🔍 Busca Semântica</strong><br/><br/>
<samp>
pgvector + embeddings + busca léxica para <strong>similaridade conceitual</strong>, não apenas palavras-chave.
</samp>
</td>
<td align="center" width="20%">
<strong>💬 Assistente RAG</strong><br/><br/>
<samp>
Respostas com <strong>fontes citadas</strong> (norma, artigo, parágrafo) e streaming SSE. Fora do caminho crítico do MVP.
</samp>
</td>
<td align="center" width="20%">
<strong>⚡ Processamento Assíncrono</strong><br/><br/>
<samp>
Celery workers para <strong>ingestão de PDFs</strong> e OCR sem bloquear a interface.
</samp>
</td>
<td align="center" width="20%">
<strong>🤖 IA Local</strong><br/><br/>
<samp>
Ollama local por padrão; geração também pode usar APIs remotas escolhidas pelo usuário. Embeddings e recuperação seguem locais.
</samp>
</td>
</tr>
</table>

Na interface: tema claro/escuro, busca rápida por teclado (⌘K/Ctrl+K), navegação por dispositivos, linha temporal e comparação de versões, e cópia da resposta em Markdown com as referências.

<br/>

## `> api_endpoints`

```bash
# Saúde do serviço
GET /api/v1/health/
GET /api/v1/health/live/
GET /api/v1/health/ready/      # banco, pgvector, Redis, migrations, Ollama e corpus

# Busca semântica vetorial (pgvector)
GET /api/v1/search/semantic/?query=zoneamento+urbano&k=5

# Resposta RAG (JSON; aceita GET ou POST)
POST /api/v1/search/answer/
Content-Type: application/json
{
  "question": "Como funciona o zoneamento?",
  "k": 5,
  "model": "llama3"
}

# Resposta RAG em tempo real (Server-Sent Events)
POST /api/v1/search/answer/stream/
Content-Type: application/json
{
  "question": "Quais os requisitos para licença de construção?",
  "k": 5,
  "session_id": 123
}

# Normas
GET /api/v1/normas/
GET /api/v1/normas/<id>/
GET /api/v1/normas/<id>/timeline/
GET /api/v1/normas/<id>/relations/
```

A lista completa de rotas está em `src/apps/legislation/api_urls.py`.

### Fluxo do RAG

```
Pergunta do usuário
    ↓
Busca híbrida (pgvector + léxica)
    ↓
Top-K dispositivos com hierarquia materializada
    ↓
Contexto jurídico formatado + prompt restrito
    ↓
Ollama local ou provedor remoto (OpenAI, Gemini, Anthropic, OpenRouter, Groq ou endpoint compatível)
    ↓
Streaming SSE + fontes citadas + verificação de grounding
```

Na tela **Configurações**, o provedor de geração pode ser alterado por navegador. Chaves de API ficam só no `sessionStorage` da aba e vão ao backend na consulta; nunca são gravadas no histórico nem no `localStorage`. Endpoints compatíveis personalizados só são aceitos em loopback (`localhost`/`127.0.0.1`/`::1`) para reduzir risco de SSRF.

<br/>

## `> configuration`

Principais variáveis do [`.env.example`](.env.example):

```bash
# Database (PostgreSQL 16 + pgvector)
POSTGRES_DB=jurix
POSTGRES_USER=jurix_user
POSTGRES_PASSWORD=jurix_pass_dev
DATABASE_URL=postgresql://jurix_user:jurix_pass_dev@db:5432/jurix

# Cache & Celery Broker (Redis)
REDIS_URL=redis://redis:6379/0
# Fora do Docker, com o override de dev: redis://localhost:16379/0

# Ollama
OLLAMA_BASE_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama3
OLLAMA_EMBEDDING_MODEL=nomic-embed-text

# Django
DJANGO_SECRET_KEY=django-insecure-dev-key-change-in-production
DEBUG=True                      # só em desenvolvimento local
ALLOWED_HOSTS=localhost,127.0.0.1,web

# Limites dos endpoints de LLM
LLM_MAX_K=20
LLM_MAX_QUESTION_LENGTH=2000
LLM_RATE_LIMIT_REQUESTS=20
LLM_RATE_LIMIT_WINDOW_SECONDS=60

# Corpus municipal SAPL (PIBIC)
SAPL_CORPUS_TARGET=300
SAPL_PILOT_SIZE=20
SAPL_CORPUS_START_YEAR=2000
```

Com `DEBUG=False`, a aplicação não sobe sem um `DJANGO_SECRET_KEY` privado. O endereço do SAPL tem padrão em `config/settings.py` (`SAPL_BASE_URL`, `https://sapl.natal.rn.leg.br/api`). Para produção, parta de `.env.production.example`.

<br/>

## `> troubleshooting`

<table align="center">
<tr>
<td align="center"><strong>Problema</strong></td>
<td align="center"><strong>Solução</strong></td>
</tr>
<tr>
<td align="center">🚫 Ollama não responde</td>
<td align="center">Inicie com <code>OLLAMA_HOST=0.0.0.0</code> ou ative "Expose to network" nas configurações</td>
</tr>
<tr>
<td align="center">⚠️ Erro de conexão PostgreSQL</td>
<td align="center">Aguarde o healthcheck do <code>db</code> ficar <code>healthy</code> em <code>docker compose ps</code></td>
</tr>
<tr>
<td align="center">🔐 Web não sobe com <code>DEBUG=False</code></td>
<td align="center">Defina um <code>DJANGO_SECRET_KEY</code> privado ou use <code>DEBUG=True</code> só em dev</td>
</tr>
<tr>
<td align="center">📦 ModuleNotFoundError</td>
<td align="center">Reconstrua: <code>docker compose up -d --build</code></td>
</tr>
<tr>
<td align="center">🔄 Celery tasks não executam</td>
<td align="center">Verifique logs: <code>docker compose logs worker</code></td>
</tr>
</table>

```bash
# 🔍 Shell nos containers
docker compose exec web bash
docker compose exec worker bash

# 🗄️ Banco direto (perfil base/dev)
docker compose exec db psql -U jurix_user -d jurix

# 🤖 Teste do Ollama a partir do container
docker compose exec web python -c "
from src.llm_engine.ollama_service import OllamaService
service = OllamaService(model='llama3')
print(service.generate_text('Teste de conexão'))
"

# 📝 Logs
docker compose logs --tail=100 -f web worker
```

<br/>

## `> project_status`

**Protótipo de pesquisa em desenvolvimento ativo, sem versão de produção declarada.** O estado real de cada subsistema, o baseline de testes e os bloqueadores ficam em [`STATE.md`](STATE.md); este README não repete esses números.

<table align="center">
<tr>
<td width="50%" valign="top">
<strong>✅ Implementado em código</strong><br/><br/>
<samp>
• Infraestrutura Docker, PostgreSQL + pgvector, Celery + Redis<br/>
• Clientes SAPL e Diário Oficial de Natal<br/>
• Download, OCR seletivo e segmentação hierárquica<br/>
• Motor de consolidação (REVOGA, ALTERA, ADICIONA, SUBSTITUI)<br/>
• Busca híbrida, assistente RAG com citações e streaming<br/>
• Interface web com tokens compartilhados e temas claro/escuro
</samp>
</td>
<td width="50%" valign="top">
<strong>⏳ Pendente</strong><br/><br/>
<samp>
• Testes fim a fim do motor e da regra <em>fail-closed</em> (T-009)<br/>
• View somente leitura da norma consolidada (T-010)<br/>
• Adjudicação humana de pelo menos 20 normas-piloto pela PGM (T-003)<br/>
• Revisão jurídica das relações e benchmark RAG com gold humano<br/>
• Auditoria de acessibilidade (conformidade WCAG não declarada)<br/>
• Gates de segurança e desempenho antes de qualquer deploy
</samp>
</td>
</tr>
</table>

**Acervo QA (18/10/2026):** a instância QA local tinha 6.662 PDFs válidos e completou a fila de 1.390 correspondências SAPL↔PDF. Todas as extrações seguem **pendentes de revisão, sem aceitação nem promoção** ao corpus de produto; esses totais valem só para aquela instância local. Resultados científicos ficam **não avaliados** até existir amostra municipal adjudicada por pessoas.

Comandos, lotes, smokes e ressalvas de cada ciclo estão no [diário de progresso](docs/archive/progress/NORMATIVE_IMPLEMENTATION_PROGRESS.md). O escopo do MVP está em [`docs/mvp.md`](docs/mvp.md) e a fila de tarefas em [`docs/backlog.md`](docs/backlog.md).

<br/>

## `> documentation`

| Documento | Conteúdo |
|---|---|
| [`STATE.md`](STATE.md) | Estado real por subsistema, baseline de testes e bloqueadores |
| [`docs/mvp.md`](docs/mvp.md) | Escopo fechado do MVP de consolidação *fail-closed* |
| [`docs/backlog.md`](docs/backlog.md) | Tarefas priorizadas (T-009 em diante) |
| [`docs/current-status.md`](docs/current-status.md) | Status de engenharia e prontidão operacional |
| [`docs/README.md`](docs/README.md) | Índice da documentação ativa |
| [`docs/research/PGM_GOLD_ADJUDICATION.md`](docs/research/PGM_GOLD_ADJUDICATION.md) | Protocolo de adjudicação humana |
| [`docs/research/NORMATIVE_GRAPH_OPERATIONS.md`](docs/research/NORMATIVE_GRAPH_OPERATIONS.md) | Validação e ativação controlada do grafo normativo |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Como contribuir sem confundir extração técnica com revisão jurídica |

`docs/archive/` guarda o histórico congelado (diários de progresso, relatórios antigos e o esboço do relatório PIBIC em `docs/archive/status/PIBIC_RELATORIO_FINAL_ESBOCO.md`).

<br/>

## `> academic_context`

**Projeto de Pesquisa:**
- **Instituição:** Universidade Federal do Rio Grande do Norte (UFRN)
- **Programa:** PIBIC (Programa Institucional de Bolsas de Iniciação Científica)
- **Área:** Engenharia Elétrica / Inteligência Artificial Aplicada ao Direito
- **Objetivo:** Desenvolver sistema de consolidação normativa inteligente para legislação municipal
- **Escopo:** Município de Natal/RN como caso de uso piloto

**Frentes de contribuição** (resultados científicos ainda não avaliados; ver [status](#-project_status)):
1. Aplicação de NLP em textos jurídicos em português
2. Uso de embeddings semânticos para busca legislativa
3. Pipeline de processamento assíncrono para ingestão de PDFs
4. Integração com sistemas legados (SAPL e Diário Oficial)
5. Rastreabilidade e consolidação automatizada de normas

<br/>

## `> future_enhancements`

<table align="center">
<tr>
<td align="center" width="25%">
<strong>📊 Analytics</strong><br/><br/>
<samp>
• Dashboard de métricas<br/>
• Visualização de grafos<br/>
• Relatórios automatizados
</samp>
</td>
<td align="center" width="25%">
<strong>🔐 Segurança</strong><br/><br/>
<samp>
• Autenticação JWT<br/>
• RBAC (controle de acesso)<br/>
• Auditoria de operações
</samp>
</td>
<td align="center" width="25%">
<strong>🌍 Escalabilidade</strong><br/><br/>
<samp>
• Suporte multi-município<br/>
• Cache distribuído<br/>
• Load balancing
</samp>
</td>
<td align="center" width="25%">
<strong>🤖 IA Avançada</strong><br/><br/>
<samp>
• Sumarização automática<br/>
• Detecção de conflitos<br/>
• Sugestões de consolidação
</samp>
</td>
</tr>
</table>

<br/>

## `> license_and_citation`

<div align="center">

<img src="https://img.shields.io/badge/License-MIT-dc2626?style=for-the-badge"/>
<img src="https://img.shields.io/badge/PIBIC-UFRN-1e40af?style=for-the-badge"/>

</div>

```bibtex
@misc{jurix2025,
  title        = {Jurix: Sistema de Consolidação Normativa e 
                  Rastreabilidade Jurídica Inteligente},
  author       = {Cauã Vitor F. Silva},
  year         = {2025},
  institution  = {Universidade Federal do Rio Grande do Norte},
  program      = {PIBIC},
  type         = {Projeto de Iniciação Científica},
  url          = {https://github.com/takaokensei/jurix}
}
```

<br/>

## `> contact`

<div align="center">
  
  <strong>Cauã Vitor F. Silva</strong>
  <br/>
  <samp>UFRN - Engenharia Elétrica</samp>
  <br/>
  <samp>PIBIC - Consolidação Normativa Inteligente</samp>
  
  <br/><br/>
  
  <a href="mailto:cauavitorfigueredo@gmail.com">
    <img src="https://img.shields.io/badge/-Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/>
  </a>
  <a href="https://github.com/takaokensei">
    <img src="https://img.shields.io/badge/-GitHub-181717?style=for-the-badge&logo=github&logoColor=white"/>
  </a>
  <a href="https://linkedin.com/in/cauã-vitor-7bb072286">
    <img src="https://img.shields.io/badge/-LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/>
  </a>

</div>

<br/>

<div align="center">
  <img src="https://img.shields.io/badge/Made_with-Django_🎯-092E20?style=for-the-badge&logo=django"/>
  <img src="https://img.shields.io/badge/Powered_by-Ollama_🤖-dc2626?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Built_at-UFRN_🎓-1e40af?style=for-the-badge"/>
</div>

<br/>

<div align="center">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=1e40af&height=120&section=footer"/>
</div>
