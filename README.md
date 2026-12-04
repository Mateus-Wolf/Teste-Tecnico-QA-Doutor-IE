# Teste Técnico de QA — Doutor-IE

Suíte de testes automatizados com **Playwright (Python + Pytest)** e relatório completo de testes exploratórios (UI, API e Regras de Negócio RN01–RN06) para a aplicação sandbox de manuais técnicos de veículos da Doutor-IE (`http://localhost:3000`).

### Resumo das Entregas

| Entregável | Descrição |
| :--- | :--- |
| [RELATORIO-DE-BUGS.md](RELATORIO-DE-BUGS.md) | 21 registros documentados (19 bugs e 2 melhorias de UX — UI, API e RN01–RN06) com evidências em `evidencias/` |
| `tests/` | 45 testes automatizados (`27 passed`, `18 xfailed` expondo bugs reais) |
| [DIARIO-DE-IA.md](DIARIO-DE-IA.md) | Registro transparente do uso de IA, erros corrigidos e decisões tomadas |

---

## Estrutura do Projeto

```text
.
├── RELATORIO-DE-BUGS.md          # Relatório detalhado dos bugs encontrados
├── DIARIO-DE-IA.md               # Registro de uso de IA durante o desafio
├── evidencias/                   # Prints e evidências dos testes manuais
├── pytest.ini                    # Configuração do Pytest e base_url
├── requirements.txt              # Dependências Python
└── tests/
    ├── conftest.py               # Fixtures (Page Objects, sessão autenticada, ApiClient)
    ├── helpers/
    │   └── api_client.py         # Cliente HTTP com X-Session-Id único por teste
    ├── pages/                    # Page Object Model (POM)
    │   ├── login_page.py
    │   ├── catalog_page.py
    │   ├── detail_page.py
    │   └── revision_page.py
    ├── ui/
    │   └── test_catalog_flow.py  # Fluxo feliz, cenários negativos/borda e bugs de UI
    ├── revisions/
    │   └── test_revisions_rules.py # Cobertura sistemática de RN01–RN06 (UI + API)
    └── api/
        └── test_api_contracts.py # Contratos JSON, status codes e isolamento de sessão
```

---

## Pré-requisitos

1. **Python 3.10+** instalado.
2. **Aplicação alvo em execução** em `http://localhost:3000` (execute `Doutor-IE-QA-test-win-x64.exe` ou o binário do seu sistema operacional).

---

## Instalação

```bash
# 1. Criar e ativar ambiente virtual
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Instalar o navegador Chromium do Playwright
playwright install chromium
```

---

## Como Executar os Testes

```bash
# Executar toda a suíte (UI, Revisões e API)
pytest

# Executar apenas testes de UI
pytest -m ui

# Executar apenas testes do Módulo de Revisões (RN01–RN06)
pytest -m revisions

# Executar apenas testes de API
pytest -m api

# Executar com navegador visível (headed)
pytest --headed

# Executar apenas os testes que expõem bugs reais documentados
pytest -m bug
```

---

## Estratégia para Testes que Expõem Bugs Reais (`@pytest.mark.bug`)

Testes que validam comportamentos esperados pelas regras de negócio mas falham devido a defeitos reais na aplicação alvo são marcados com `@pytest.mark.bug` e `@pytest.mark.xfail(strict=True, reason="...")`:

- **Não mascaram o defeito:** a asserção exige o comportamento correto especificado.
- **Documentam o bug:** cada teste indica explicitamente qual `[BUG-XX]` ou regra (`RN01–RN06`) está sendo violada.
- **Garantem detecção de correção (`strict=True`):** quando o bug for corrigido na aplicação, o teste passará a sinalizar `XPASS` (falhando para avisar que a marcação `xfail` deve ser removida).

---

## Isolamento de Estado

Como favoritos e histórico de revisões ficam em memória no servidor, tanto o helper `ApiClient` (testes de API) quanto a fixture automática `_isolate_ui_session` em `tests/conftest.py` (testes de UI) injetam um header **`X-Session-Id`** único por teste, evitando interferência entre execuções consecutivas.
