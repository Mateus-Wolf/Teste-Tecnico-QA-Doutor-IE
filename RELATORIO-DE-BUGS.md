# Relatório de Bugs — Teste Técnico de QA (Doutor-IE)

> **Ambiente:** `http://localhost:3000` (executável sandbox local)  
> **Total de registros encontrados:** 21 (**19 Bugs** e **2 Melhorias de UX** — UI, API e Regras de Negócio RN01–RN06)

| Severidade | Tipo | Quantidade | IDs |
| :--- | :--- | :---: | :--- |
| **Crítica** | Bug | 1 | `[BUG-02]` |
| **Alta** | Bug | 4 | `[BUG-03]`, `[BUG-15]`, `[BUG-17]`, `[BUG-19]` |
| **Média** | Bug | 14 | `[BUG-04]`–`[BUG-13]`, `[BUG-16]`, `[BUG-18]`, `[BUG-20]`, `[BUG-21]` |
| **Baixa** | Melhoria (UX) | 2 | `[BUG-01]`, `[BUG-14]` |

---

### [BUG-01] Botão de ocultar e visualizar senha
- **Tipo:** Melhoria (UX)
- **Severidade:** Baixa
- **Onde:** Tela de Login
- **Passos para reproduzir:**
  1. Acessar a tela de login.
  2. Preencher o campo de senha.
- **Resultado esperado:** Deveria existir um botão para ocultar e exibir a senha.
- **Resultado obtido:** Esse botão não existe.
- **Evidência:**
  ![Campo de senha sem botão de visualizar/ocultar](evidencias/bug-01-1.png)

---

### [BUG-02] Ausência de validação de senha no login (autenticação sem senha ou com senha incorreta)
- **Tipo:** Bug
- **Severidade:** Crítica
- **Onde:** Tela de Login / Endpoint `POST /api/login`
- **Passos para reproduzir:**
  1. Acessar a tela de login (ou enviar requisição para `POST /api/login`).
  2. Informar um e-mail válido (ex.: `qa@doutor-ie.com`).
  3. Deixar o campo de senha vazio ou informar uma senha incorreta.
  4. Realizar o login.
- **Resultado esperado:** O sistema deveria validar a senha informada, impedir o acesso quando a senha estiver vazia ou incorreta e retornar uma mensagem de erro apropriada (`401 Unauthorized`).
- **Resultado obtido:** O sistema permite o acesso normalmente mesmo com a senha incorreta ou vazia.
- **Evidência:**
```json
{
  "email": "qa@doutor-ie.com",
  "password": ""
}
```

---

### [BUG-03] Perda de sessão ao atualizar a página (F5)
- **Tipo:** Bug
- **Severidade:** Alta
- **Onde:** Tela Inicial (após login)
- **Passos para reproduzir:**
  1. Realizar o login no sistema.
  2. Acessar a tela inicial.
  3. Pressionar `F5` (atualizar a página).
- **Resultado esperado:** O sistema deveria manter a sessão do usuário autenticada (persistência de sessão) e permanecer na tela inicial.
- **Resultado obtido:** Ao atualizar a página, a sessão é perdida e o sistema redireciona novamente para a tela de login.
- **Evidência:** Reproduzível ao pressionar `F5` na tela inicial após o login.

---

### [BUG-04] Contador/hint de favoritos não atualiza ao desmarcar item na Home
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela Inicial (Home) — Contador de Favoritos no canto superior direito
- **Passos para reproduzir:**
  1. Acessar a tela inicial (Home).
  2. Marcar um ou mais itens como favorito.
  3. Desmarcar um item que estava marcado como favorito.
- **Resultado esperado:** O contador/hint de favoritos no canto superior direito deveria ser atualizado imediatamente, refletindo a quantidade atual de itens favoritados.
- **Resultado obtido:** O contador não atualiza em tela ao desmarcar o item, só refletindo o valor real após recarregar a página e autenticar novamente (ver `[BUG-03]`).
- **Evidência:**
  ![Itens na Home](evidencias/bug-04-1.png)
  ![Contador de Favoritos desatualizado](evidencias/bug-04-2.png)

---

### [BUG-05] Contador de favoritos soma itens duplicados ao favoritar, desfavoritar e favoritar novamente
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela Inicial (Home) — Contador de Favoritos
- **Passos para reproduzir:**
  1. Acessar a tela inicial (Home).
  2. Marcar 4 itens como favoritos.
  3. Desmarcar 2 desses itens.
  4. Marcar novamente os mesmos 2 itens como favoritos.
- **Resultado esperado:** O contador de favoritos deveria exibir a quantidade real de itens favoritados (`4`).
- **Resultado obtido:** Os itens são somados novamente ao contador, passando a exibir `6` favoritos em vez de `4`.
- **Evidência:**
  ![4 itens marcados como favoritos](evidencias/bug-05-1.png)
  ![Contador exibindo 6 favoritos](evidencias/bug-05-2.png)

---

### [BUG-06] Ordenação por ano não alterna entre crescente e decrescente
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela Inicial (Home) — Botão de ordenação por Ano (`Ano ↑` / `Ano ↓`)
- **Passos para reproduzir:**
  1. Acessar a tela inicial (Home).
  2. Clicar no botão de ordenação por ano pela primeira vez (`Ano ↑`).
  3. Clicar novamente no botão de ordenação por ano (`Ano ↓`).
- **Resultado esperado:** Ao clicar novamente no botão de ordenação, a lista de veículos deveria inverter a ordem (passando do mais antigo para o mais recente).
- **Resultado obtido:** A seta do botão muda de direção (`Ano ↑` para `Ano ↓`), porém a listagem dos veículos permanece inalterada (mantendo apenas do mais recente para o mais antigo).
- **Evidência:**
  ![Ordenação inicial Ano ↑](evidencias/bug-06-1.png)
  ![Após clicar novamente Ano ↓ sem alterar a ordem](evidencias/bug-06-2.png)

---

### [BUG-07] Campo de busca é sensível a maiúsculas e minúsculas (case-sensitive)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela Inicial (Home) — Campo de busca ("Buscar por marca ou modelo...")
- **Passos para reproduzir:**
  1. Acessar a tela inicial (Home).
  2. Digitar no campo de busca um termo existente variando maiúsculas/minúsculas (ex.: `TOYOTA` ou `argo`).
- **Resultado esperado:** A busca deveria ser case-insensitive, retornando os veículos correspondentes independentemente da capitalização (ex.: `Toyota Corolla` ao buscar `TOYOTA`, ou `Fiat Argo` ao buscar `argo`).
- **Resultado obtido:** Nenhum veículo é exibido quando há qualquer diferença de capitalização em relação ao texto original.
- **Evidência:**
  ![Listagem completa com Toyota Corolla e Fiat Argo](evidencias/bug-07-1.png)
  ![Busca por TOYOTA sem resultados](evidencias/bug-07-2.png)
  ![Busca por argo sem resultados](evidencias/bug-07-3.png)

---

### [BUG-08] Campo de quilometragem permite valores acima do limite da regra de negócio (RN01)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Revisão do veículo — Campo "Quilometragem" / `POST /api/vehicles/:id/revisions`
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Preencher o campo "Quilometragem" com um número superior a `999999` (ex.: `1000000` ou `9999994353534534324`).
- **Resultado esperado:** Conforme a regra **RN01**, o campo deveria aceitar apenas valores inteiros entre `0` e `999999`, impedindo ou rejeitando valores fora desse intervalo.
- **Resultado obtido:** O sistema permite informar e salvar números superiores a `999999` sem bloqueio ou validação.
- **Evidência:**
  ![Campo Quilometragem aceitando valor acima de 999999](evidencias/bug-08-1.png)

---

### [BUG-09] Campo "Data da revisão" permite selecionar ou inserir datas futuras (RN02)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Revisão do veículo — Campo "Data da revisão" / `POST /api/vehicles/:id/revisions`
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Informar uma data futura no campo "Data da revisão" (ex.: `30/01/2030` ou o dia seguinte à data atual).
- **Resultado esperado:** Conforme a regra **RN02**, o sistema deveria impedir a seleção/inserção de datas futuras.
- **Resultado obtido:** O sistema permite informar e salvar uma data futura sem bloqueio ou validação.
- **Evidência:**
  ![Campo Data da revisão aceitando data futura](evidencias/bug-09-1.png)

---

### [BUG-10] Campo "Data da revisão" permite inserir datas inexistentes/inválidas
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Revisão do veículo — Campo "Data da revisão"
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Informar uma data inválida/inexistente no campo "Data da revisão" (ex.: `31/02/2026`).
- **Resultado esperado:** O sistema deveria validar a data informada e impedir ou sinalizar erro para datas inválidas (como 31 de fevereiro).
- **Resultado obtido:** O sistema permite inserir uma data inválida sem bloqueio ou mensagem de erro.
- **Evidência:**
  ![Campo Data da revisão aceitando data inválida 31/02/2026](evidencias/bug-10-1.png)

---

### [BUG-11] Campo de quilometragem permite valores negativos (RN01)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Revisão do veículo — Campo "Quilometragem" / `POST /api/vehicles/:id/revisions`
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Preencher o campo "Quilometragem" com um número negativo (ex.: `-1` ou `-14939943`).
- **Resultado esperado:** Conforme a regra **RN01**, o campo deveria aceitar apenas valores inteiros entre `0` e `999999`, rejeitando números negativos.
- **Resultado obtido:** O sistema permite digitar e salvar números negativos sem bloqueio ou validação.
- **Evidência:**
  ![Campo Quilometragem aceitando valor negativo](evidencias/bug-11-1.png)

---

### [BUG-12] Campos "Tipo do óleo" e "Quantidade de óleo (L)" não são validados como obrigatórios ao marcar troca de óleo (RN04)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Revisão do veículo — Seção "Houve troca de óleo" / `POST /api/vehicles/:id/revisions`
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Preencher os campos principais (Quilometragem, Data da revisão, Tipo de revisão).
  3. Marcar a opção "Houve troca de óleo".
  4. Deixar os campos "Tipo do óleo" e "Quantidade de óleo (L)" vazios.
  5. Prosseguir/salvar ou concluir a revisão.
- **Resultado esperado:** Conforme a regra **RN04**, ambos os campos deveriam ser obrigatórios e o sistema deveria impedir o prosseguimento sem o preenchimento deles.
- **Resultado obtido:** O sistema permite prosseguir mesmo com os campos "Tipo do óleo" e "Quantidade de óleo (L)" vazios.
- **Evidência:**
  ![Campos de óleo vazios com troca de óleo marcada](evidencias/bug-12-1.png)

---

### [BUG-13] Campo "Observações" permite digitar mais de 300 caracteres e trunca silenciosamente ao salvar (RN05)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Revisão do veículo — Campo "Observações" / `POST /api/vehicles/:id/revisions`
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Digitar mais de 300 caracteres no campo "Observações" (ex.: 301 caracteres).
  3. Clicar em "Salvar rascunho" ou "Concluir revisão".
- **Resultado esperado:** Conforme a regra **RN05**, valores acima de 300 caracteres devem gerar erro de validação — nunca truncamento silencioso.
- **Resultado obtido:** O sistema permite digitar além de 300 caracteres e, ao salvar, descarta silenciosamente o texto excedente mantendo apenas os primeiros 300 caracteres.
- **Evidência:**
  ![Texto com mais de 300 caracteres antes de salvar](evidencias/bug-13-1.png)
  ![Texto truncado para 300 caracteres após salvar](evidencias/bug-13-2.png)

---

### [BUG-14] Sistema permite salvar rascunho de revisão sem nenhum dado preenchido
- **Tipo:** Melhoria (UX)
- **Severidade:** Baixa
- **Onde:** Tela de Revisão do veículo — Botão "Salvar rascunho"
- **Passos para reproduzir:**
  1. Acessar a tela de revisão de um veículo.
  2. Não preencher nenhum campo do formulário.
  3. Clicar no botão "Salvar rascunho".
- **Resultado esperado:** O sistema deveria impedir o salvamento de um rascunho totalmente vazio ou exigir pelo menos um campo preenchido.
- **Resultado obtido:** O sistema salva normalmente o rascunho sem nenhum dado, exibindo registros vazios ("Não informado" / "Data não informada · — km") no Histórico de revisões.
- **Evidência:**
  ![Histórico de revisões com rascunhos salvos sem dados](evidencias/bug-14-1.png)

---

### [BUG-15] Revisão concluída pode ser editada e revertida para rascunho via API (RN06)
- **Tipo:** Bug
- **Severidade:** Alta
- **Onde:** Endpoint `PUT /api/revisions/:id` (Módulo de Revisões)
- **Passos para reproduzir:**
  1. Enviar `POST /api/vehicles/1/revisions` com dados válidos e `"status": "completed"` (incluindo header `X-Session-Id`).
  2. Obter o `id` retornado na criação.
  3. Enviar `PUT /api/revisions/:id` alterando a quilometragem e definindo `"status": "draft"`.
- **Resultado esperado:** Conforme a regra **RN06**, uma revisão concluída não pode ser editada nem voltar ao estado de rascunho; a API deveria rejeitar a requisição com status `400`, `403` ou `409`.
- **Resultado obtido:** A API aceita a alteração, reverte a revisão concluída para rascunho e retorna status `200 OK`.
- **Evidência:** Reproduzido automaticamente pelo teste `test_bug15_rn06_completed_revision_cannot_be_edited_or_reverted_to_draft` em `tests/revisions/test_revisions_rules.py` (ex.: `PUT /api/revisions/20` retornou `200 OK`).

---

### [BUG-16] Endpoint de veículo por ID retorna status 200 para ID inexistente
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Endpoint `GET /api/vehicles/:id`
- **Passos para reproduzir:**
  1. Enviar uma requisição `GET http://localhost:3000/api/vehicles/99999` (ID inexistente no catálogo).
- **Resultado esperado:** A API deveria retornar status HTTP `404 Not Found` indicando que o recurso não foi encontrado.
- **Resultado obtido:** A API retorna status HTTP `200 OK` com corpo `{}`.
- **Evidência:** Reproduzido automaticamente pelo teste `test_api_bug16_vehicle_not_found_returns_404` em `tests/api/test_api_contracts.py` (`GET http://localhost:3000/api/vehicles/99999` retornou `status=200`).

---

### [BUG-17] Paginação de veículos pula a primeira página (erro de offset em `GET /api/vehicles`)
- **Tipo:** Bug
- **Severidade:** Alta
- **Onde:** Endpoint `GET /api/vehicles?page=&limit=`
- **Passos para reproduzir:**
  1. Enviar `GET http://localhost:3000/api/vehicles` e observar que os primeiros veículos do catálogo são `id: 1` (Chevrolet Onix) e `id: 2` (Chevrolet Cruze).
  2. Enviar `GET http://localhost:3000/api/vehicles?page=1&limit=2`.
- **Resultado esperado:** A página `1` com `limit=2` deveria retornar os dois primeiros veículos do catálogo (`id: 1` e `id: 2`).
- **Resultado obtido:** A API calcula o offset como `page * limit` em vez de `(page - 1) * limit`, pulando os dois primeiros veículos e retornando `id: 3` (Fiat Argo) e `id: 4` (Volkswagen Gol).
- **Evidência:**
```json
{
  "total": 8,
  "page": 1,
  "limit": 2,
  "data": [
    { "id": 3, "brand": "Fiat", "model": "Argo", "year": 2023 },
    { "id": 4, "brand": "Volkswagen", "model": "Gol", "year": 2019 }
  ]
}
```

---

### [BUG-18] `POST /api/favorites` aceita `vehicleId` inexistente e permite duplicatas
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Endpoints `POST /api/favorites` e `GET /api/favorites`
- **Passos para reproduzir:**
  1. Enviar `POST http://localhost:3000/api/favorites` com `{"vehicleId": 99999}` e header `X-Session-Id`.
  2. Enviar `POST http://localhost:3000/api/favorites` duas vezes com `{"vehicleId": 1}`.
  3. Consultar `GET http://localhost:3000/api/favorites`.
- **Resultado esperado:** A API deveria retornar `404` ou `400` para `vehicleId` inexistente e impedir a duplicação do mesmo veículo nos favoritos, mantendo `count` igual ao tamanho de `data`.
- **Resultado obtido:** A API retorna `201 Created` para o ID inexistente e para a duplicata, resultando em `count: 3` enquanto `data` contém 2 registros duplicados do mesmo veículo (`id: 1`).
- **Evidência:**
```json
{
  "count": 3,
  "data": [
    { "id": 1, "brand": "Chevrolet", "model": "Onix", "year": 2022 },
    { "id": 1, "brand": "Chevrolet", "model": "Onix", "year": 2022 }
  ]
}
```

---

### [BUG-19] Endpoints da API não validam autenticação (acesso sem token)
- **Tipo:** Bug
- **Severidade:** Alta
- **Onde:** Endpoints `/api/favorites`, `/api/vehicles/:id/revisions`, `/api/revisions/:id`
- **Passos para reproduzir:**
  1. Sem realizar login e sem enviar header `Authorization` (ou qualquer token), enviar `POST http://localhost:3000/api/favorites` com `{"vehicleId": 1}` e `X-Session-Id`.
  2. Enviar `POST http://localhost:3000/api/vehicles/1/revisions` sem token.
- **Resultado esperado:** Rotas autenticadas deveriam exigir o token retornado em `POST /api/login` e retornar `401 Unauthorized` quando ausente ou inválido.
- **Resultado obtido:** Todas as rotas respondem normalmente com `200`/`201` sem qualquer verificação de autenticação.
- **Evidência:** `POST /api/favorites` sem token retornou `201 Created` (`{"vehicleId":1,"count":1}`).

---

### [BUG-20] Capacidade do tanque de combustível exibida dividida por 10 na tela de detalhes
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Tela de Detalhes do Veículo — Campo "Capacidade do tanque" (`data-testid="spec-fuel-tank"`)
- **Passos para reproduzir:**
  1. Consultar `GET http://localhost:3000/api/vehicles/1/specs` e verificar `"fuelTankLiters": 44`.
  2. Na interface, abrir o manual do veículo **Chevrolet Onix** (`id: 1`) e verificar o campo "Capacidade do tanque".
- **Resultado esperado:** O sistema deveria exibir `44 L`, correspondendo ao valor retornado pela API (`fuelTankLiters: 44`).
- **Resultado obtido:** O front-end divide o valor por 10 (`specs.fuelTankLiters / 10`), exibindo `4,4 L`.
- **Evidência:** API retorna `"fuelTankLiters": 44`, enquanto `data-testid="spec-fuel-tank"` renderiza `4,4 L`.

---

### [BUG-21] Histórico de revisões ordena por ordem reversa de inserção (LIFO) em vez da data da revisão (RN06)
- **Tipo:** Bug
- **Severidade:** Média
- **Onde:** Endpoint `GET /api/vehicles/:id/revisions` / Histórico de revisões
- **Passos para reproduzir:**
  1. Cadastrar três revisões fora de ordem cronológica para o mesmo veículo via `POST /api/vehicles/2/revisions`: ontem, hoje e anteontem.
  2. Consultar `GET /api/vehicles/2/revisions`.
- **Resultado esperado:** Conforme a regra **RN06**, o histórico deveria ser ordenado pela data da revisão (mais recente primeiro: `[hoje, ontem, anteontem]`).
- **Resultado obtido:** A API retorna os registros na ordem inversa de criação (`[anteontem, hoje, ontem]`), exibindo uma revisão mais antiga no topo sempre que registrada posteriormente.
- **Evidência:** Reproduzido automaticamente pelo teste `test_bug21_rn06_history_ordered_most_recent_first` em `tests/revisions/test_revisions_rules.py`.
