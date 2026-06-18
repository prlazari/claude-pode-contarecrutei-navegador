# Rotina: Distribuição de Demos para Closers

Distribui automaticamente as demos agendadas no Google Calendar entre os closers
da Recrutei, equilibrando o placar do mês. **Todo o fluxo roda no próprio Claude
Code** — sem VPS e **sem Supabase**.

> Substituição do Supabase: a idempotência e o histórico de atribuições, que antes
> dependiam das tabelas `demo_atribuicoes` e `task_executions`, agora são mantidos
> **pelo próprio Claude** em arquivos versionados neste repositório
> (`ledger/atribuicoes.jsonl` e `ledger/execucoes.jsonl`). A fonte de verdade para
> "já atribuído?" é a **lista de participantes do evento no calendário**.

---

## Pré-requisitos de ambiente

A rotina depende de hosts/credenciais que **precisam estar liberados no allowlist
de rede do ambiente** onde ela roda. No ambiente de execução remota padrão do
Claude Code (web) apenas as APIs do Google estão liberadas; valide antes:

| Recurso | Host | Necessário para |
| --- | --- | --- |
| Google Calendar (MCP) | — | ler/atualizar eventos |
| Google Sheets API | `sheets.googleapis.com` | ler o placar do mês |
| WebSearch / WebFetch | — | pesquisar a empresa (briefing) |
| Evolution API (WhatsApp) | `EVOLUTION_URL` | notificar o closer |

> Se o host do WhatsApp **não** estiver no allowlist (ou faltar a credencial), a
> rotina **não envia a mensagem**: ela monta o briefing e o entrega como saída
> (status `partial`), registrando o motivo em `execucoes.jsonl`. Nunca falhar
> silenciosamente.

### Credenciais (via variáveis de ambiente — nunca hardcode)

Leia tudo de variáveis de ambiente / secrets do trigger. **Não** commitar valores
reais neste arquivo.

```
PLANILHA_DEMOS_ID      # ID da planilha de demos
PLANILHA_API_KEY       # API key (somente leitura) do Google Sheets
EVOLUTION_URL          # base URL da Evolution API
EVOLUTION_KEY          # apikey da Evolution
EVOLUTION_INST         # nome da instância (ex.: carol-recrutei)
```

A aba do mês corrente é o nome do mês em PT-BR maiúsculo (`JUNHO`, `JULHO`, ...).
Colunas relevantes: **CLOSER** (idx 3) e **TIPO** (idx 4).

---

## Closers

Configuração com flag de disponibilidade. Closers `ativo: false` (ex.: férias)
**ficam fora da distribuição** mas continuam contando no placar histórico.

```python
CLOSERS = {
    "CAMILA": {"email": "camila.carvalho@recrutei.com.br", "colorId": "4",  "whatsapp": "5511936187622", "ativo": True},
    "DANIEL": {"email": "daniel.ian@recrutei.com.br",      "colorId": "10", "whatsapp": "5534998063583", "ativo": True},
    "AMANDA": {"email": "amanda.maria@recrutei.com.br",    "colorId": "6",  "whatsapp": "5581999589023", "ativo": True},
    "MURILO": {"email": "murilo.correa@recrutei.com.br",   "colorId": "8",  "whatsapp": "5514998031002", "ativo": False},  # férias
}
```

---

## Elegibilidade de um evento

Um evento entra na distribuição **somente se as duas condições forem verdadeiras**:

1. O título **começa** com um dos títulos genéricos previstos abaixo; **e**
2. **Nenhum** e-mail de closer (`CLOSERS[*]["email"]`) está nos `attendees`.

Títulos genéricos previstos:

```
[DEMO] AGENDA CHAT SITE   | [DEMO] AGENDA RÊ      | [DEMO] AGENDA ULTRA
[DEMO] RECRUTEI + 1       | [DEMO] RECRUTEI + 2   | [DEMO] RECRUTEI + 3 | [DEMO] RECRUTEI + 8
[DEMO NOVIDADES]          | ULTRA - Para seu RH ir além
```

Qualquer evento que já tenha um closer nos attendees é considerado **já atribuído**
(inclusive quando alguém atribuiu manualmente) e **não deve ser tocado** — sem
renomear, sem trocar cor, sem WhatsApp.

---

## Fluxo passo a passo

### Passo 0 — Janela de execução
Só processar entre **07h e 20h (America/Sao_Paulo), seg–sex**. Fora disso:
registrar `execucoes.jsonl` com `status=skipped`, `summary="Fora da janela"` e
encerrar.

### Passo 1 — Buscar eventos
`list_events` no calendário `recrutei.oficial@gmail.com`, de agora até **+15 dias**.
Filtrar pela regra de **Elegibilidade** acima. Lista vazia →
`execucoes.jsonl status=skipped, summary="Nada a distribuir"` → encerrar.

### Passo 2 — Extrair dados (da `description`)
- `empresa` → "Qual nome da sua empresa?" / "Nome da sua empresa."
- `n_funcionarios` → "Número de funcionários" / "Quantos funcionários"
- `nome_lead`, `telefone`
- `meet_link` → `hangoutLink`/`conferenceUrl` do evento ou na description
- `consultoria` → campo "Você se considera uma consultoria? Ou uma empresa?"

### Passo 3 — Classificar empresa
```
if n_func >= 700:                       tipo = "ICP"
elif n_func >= 200:                     tipo = "PUBLICO_2"
elif consultoria_rh and n_func < 50:    tipo = "CONSULTORIA"   # RH/headhunter/people
else:                                   tipo = "FORA_DO_ICP"
```

### Passo 4 — Conflitos de agenda
Para cada closer **ativo**, verificar se há outro evento **sobreposto** ao slot
com o e-mail dele nos attendees (eventos que terminam exatamente no início do slot
**não** contam como conflito). Closer com conflito = indisponível para esse evento.

### Passo 5 — Ler placar do mês
`GET https://sheets.googleapis.com/v4/spreadsheets/{PLANILHA_DEMOS_ID}/values/{MES}?key={PLANILHA_API_KEY}`
Contar por CLOSER (idx 3) e TIPO (idx 4). Montar:
```
placar = {"CAMILA": {"<tipo>": n, ..., "total": n}, ...}
```
> Obs.: a coluna TIPO da planilha hoje usa rótulos como `EMPRESA`/`CONSULTORIA`,
> que não batem 1:1 com `ICP/PUBLICO_2/FORA_DO_ICP`. Quando não houver contagem do
> tipo classificado, trate como 0 e o desempate cai no `total`.

### Passo 6 — Escolher closer
```
disponiveis = [c for c in CLOSERS if CLOSERS[c]["ativo"] and sem_conflito(c)]
closer = min(disponiveis, key=lambda c: (placar[c].get(tipo, 0), placar[c]["total"]))
# empate total → ordem determinística do dict CLOSERS
```
Se `disponiveis` vazio: registrar em `execucoes.jsonl` (artifacts) e seguir para o
próximo evento, sem atribuir.

### Passo 7 — Atualizar evento (GCal)
`update_event` no calendário `recrutei.oficial@gmail.com`:
- `summary`: `"[DEMO] Recrutei + {empresa}"` (se o título começa com `ULTRA`,
  preservar o prefixo e só garantir `+ {empresa}` no final)
- `colorId`: `CLOSERS[closer]["colorId"]`
- adicionar attendee `CLOSERS[closer]["email"]`
- ⚠️ **Nunca remover** attendees existentes.

> **Antes de escrever, releia o evento** (`get_event`). Se nesse meio-tempo um
> closer apareceu nos attendees (atribuição manual concorrente), **aborte** a
> atribuição desse evento — a escolha humana vence.

### Passo 8 — Registrar atribuição (ledger próprio — substitui Supabase)
Acrescentar **uma linha JSON** em `ledger/atribuicoes.jsonl` (idempotente por
`event_id`; se já existe linha com aquele `event_id`, não duplicar):
```json
{"ts":"<ISO>","event_id":"...","data_agenda":"...","closer":"DANIEL","empresa":"...","tipo":"FORA_DO_ICP","titulo_original":"...","titulo_novo":"...","whatsapp_enviado":true}
```

### Passo 9 — Pesquisar empresa (briefing)
`WebSearch "{empresa} site oficial vagas abertas"` → `WebFetch` no portal de vagas
→ até 3 vagas mais recentes.

### Passo 10 — Notificar o closer (WhatsApp via Evolution)
Se o host da Evolution estiver no allowlist e a credencial existir, `POST`
`{EVOLUTION_URL}/message/sendText/{EVOLUTION_INST}` com header `apikey` e o template
abaixo. Caso contrário, entregar o briefing como saída e marcar
`whatsapp_enviado=false`.

- **Não** enviar WhatsApp se o evento já tinha closer antes deste ciclo.
- Múltiplas demos do mesmo closer no mesmo dia → um bloco por evento na mesma mensagem.

Template:
```
Olá {NOME}! 👋

📅 *Demo marcada — hora de se preparar!* 🚀

━━━━━━━━━━━━━━━━━━━
🕐 *{HH}h{MM} | {EMPRESA}*
🎥 {MEET_LINK}
🏢 {TIPO} | {N} funcionários | {V} vagas/mês
👤 Lead: {NOME_LEAD} ({TELEFONE})
🌐 {SITE ou "Site não localizado"}
📌 Vagas abertas:
  • {VAGA_1}
  • {VAGA_2}
━━━━━━━━━━━━━━━━━━━
Boa sorte na demo, {NOME}! 💪🎯
```

### Passo 11 — Telemetria própria (substitui task_executions)
Acrescentar **uma linha JSON** em `ledger/execucoes.jsonl` (sempre, inclusive em
falha total):
```json
{"task_id":"demo-distribuicao-closers","started_at":"...","finished_at":"...","duration_ms":0,
 "status":"success|partial|skipped|failed",
 "summary":"...",
 "metrics":{"demos_encontradas":0,"demos_elegiveis":0,"demos_distribuidas":0,
            "breakdown_por_closer":{"CAMILA":0,"DANIEL":0,"AMANDA":0,"MURILO":0},
            "erros_nao_fatais":0,"whatsapp_enviados":0},
 "artifacts":{"event_ids":[],"sem_closer_disponivel":[]}}
```

---

## Agendamento

> **Não existe ferramenta `CronCreate` no ambiente.** O agendamento é feito como um
> **trigger / scheduled session na interface web do Claude Code**
> (https://code.claude.com/docs/en/claude-code-on-the-web).

Configuração desejada do trigger:
- Frequência: a cada **30 min**
- Dias: **seg–sex**
- Janela: **07h–20h** (`America/Sao_Paulo`) — a própria rotina revalida no Passo 0
- Prompt: *"Rode a rotina de distribuição de demos conforme
  `distribuicao-demos/SKILL.md`: busque eventos elegíveis no calendário
  recrutei.oficial@gmail.com nos próximos 15 dias (título genérico previsto E sem
  closer nos attendees), distribua pelos closers ativos conforme o placar do mês,
  atualize os eventos, notifique via WhatsApp quando possível e registre atribuições
  e telemetria em `distribuicao-demos/ledger/`."*

---

## Restrições

- Só atuar em eventos com **título genérico previsto E sem closer** nos attendees.
- **Nunca remover** attendees; **nunca criar** eventos — apenas atualizar.
- Atribuição manual concorrente **vence** a automação (reler antes de escrever).
- Closers `ativo: false` (férias) ficam fora da distribuição.
- Registrar telemetria **sempre**, inclusive em falha total.
- Não executar fora de 07h–20h seg–sex.
