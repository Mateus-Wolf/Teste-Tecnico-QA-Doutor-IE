# Diário de Uso de IA — Teste Técnico de QA (Doutor-IE)

Registro transparente de como a IA foi utilizada ao longo do desafio técnico.

Modelos utilizados:
- Gemini 4 Hydrogen
- Gemini 4 Neon
- Claude Sonnet 5.5

---

## 1. Prompts-chave que mais ajudaram

- **"Terminei a primeira leva de testes manuais na UI, agora preciso de sua ajuda para a criação dos testes automatizados, vamos utilizar Playwright"**
  - Ajudou a mapear exatamente o que já estava concluído e estruturar o plano completo da Parte 2 (automação com Playwright, cobertura de RN01–RN06 e testes de API).
  - Consolidou no `RELATORIO-DE-BUGS.md` os dois bugs extras descobertos durante a execução dos testes automatizados (`[BUG-15]` e `[BUG-16]`).
- **"Vamos focar agora em testes voltados para a API, ela utiliza http://localhost:3000/api"**
  - Disparou uma bateria exploratória focada diretamente nos endpoints da API REST, revelando mais 4 bugs reais (`[BUG-17]` a `[BUG-20]`).

---

## 2. Onde a IA ajudou bem

- **Estruturação profissional do projeto de automação:** criação rápida e organizada de Page Object Models (`tests/pages/`), fixtures no `conftest.py` e helper `ApiClient` com isolamento automático via header `X-Session-Id` único por teste.
- **Cobertura sistemática de valores-limite (RN01–RN06):** geração de testes parametrizados cobrindo limites exatos de quilometragem (`-1`, `0`, `999999`, `1000000`, `10.5`), datas (hoje vs. amanhã), troca de óleo (`0`, `0.1`, `10`, `10.1`), observações (`300` vs. `301` caracteres) e transição de estados.
- **Descoberta de bugs adicionais via testes de API:** ao executar a suíte e a exploração direta contra `http://localhost:3000/api`, identificamos 7 defeitos extras que não haviam sido capturados apenas na UI: `[BUG-15]` (revisão concluída podendo ser editada/revertida para rascunho via `PUT /api/revisions/:id`), `[BUG-16]` (`GET /api/vehicles/99999` retornando `200` em vez de `404`), `[BUG-17]` (erro de offset na paginação `GET /api/vehicles?page=1&limit=2`), `[BUG-18]` (`POST /api/favorites` aceitando `vehicleId` inexistente e duplicatas), `[BUG-19]` (rotas da API sem verificação de autenticação/token), `[BUG-20]` (divergência API × UI onde `fuelTankLiters` é exibido dividido por 10) e `[BUG-21]` (histórico de revisões ordenado por ordem inversa de inserção/LIFO em vez da data da revisão).
- **Estratégia de `xfail(strict=True)`:** documentação clara dos testes que expõem bugs reais sem mascarar as asserções esperadas.
- **Documentação e organização do repositório:** criação do `README.md`, `requirements.txt`, `pytest.ini`, `.gitignore`, padronização da formatação do `RELATORIO-DE-BUGS.md` e organização dos commits incrementais no Git.
- **Revisão final dos testes automatizados e do relatório manual:** revisão geral do repositório para eliminar inconsistências, ampliar a cobertura de borda em RN01–RN06 e contratos de API (revelando o `[BUG-21]` na ordenação do histórico) e distinguir explicitamente defeitos (`Bug`) de sugestões de usabilidade (`Melhoria (UX)` em `[BUG-01]` e `[BUG-14]`).

---

## 3. Onde a IA errou ou precisou de correção

- **Importação do módulo `tests` no Pytest:** na primeira execução do `pytest`, ocorreu `ModuleNotFoundError: No module named 'tests'` porque o `pytest.ini` inicial não incluía `pythonpath = .`. O erro foi identificado imediatamente ao rodar a suíte e corrigido adicionando `pythonpath = .` no `pytest.ini`.
- **Formatação de quilometragem na UI:** no teste `test_revisions_happy_path_complete_with_oil_change`, a IA assumiu que a interface exibiria `45.000` (com separador de milhar), mas a aplicação renderiza `45000 km`. O erro apareceu na primeira execução real no Chromium e foi corrigido ajustando a asserção para `45000 km`.

---

## 4. Decisões tomadas pelo candidato contra ou além da sugestão da IA

- **Realizar toda a exploração manual antes de acionar a IA:** optei por testar manualmente cada tela, regra de negócio e coletar todas as evidências visuais (`evidencias/`) por conta própria antes de pedir ajuda na automação, garantindo domínio real sobre a aplicação e evitando depender de suposições da IA.
- **Escolha de Python em vez de TypeScript:** embora TypeScript seja o padrão mais comum no ecossistema Playwright, escolhi **Python + Pytest** por preferência técnica e familiaridade, mantendo a mesma organização de Page Object Model e isolamento de testes.
