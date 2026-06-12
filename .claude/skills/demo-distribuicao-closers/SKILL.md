# Skill: demo-distribuicao-closers

Distribui demos pendentes do Google Calendar para os closers disponíveis da Recrutei, registra as atribuições no Supabase e notifica cada closer via WhatsApp (Evolution API/SSH) ou Slack DM (fallback).

## Quando invocar

Sempre que pedido explicitamente: "distribua os demos", "rode a distribuição de demos", "atribua os demos aos closers", ou como tarefa agendada diária.

## Closers ativos

| Closer  | E-mail                           |
|---------|----------------------------------|
| Camila  | camila.carvalho@recrutei.com.br  |
| Amanda  | amanda.maria@recrutei.com.br     |
| Daniel  | daniel.ian@recrutei.com.br       |
| Murilo  | murilo.correa@recrutei.com.br    |

Paulo (paulo@recrutei.com.br) é admin, só recebe demos excepcionais.

## Infraestrutura

- **Calendário de demos**: Google Calendar `recrutei.oficial@gmail.com`
- **Banco de dados**: Supabase projeto `vkvutasbuvmbhdbiwrzh` (`claude-rotinas-log`), tabela `demo_atribuicoes`
- **Telemetria**: tabela `task_executions`, `task_id = 'demo-distribuicao-closers'`
- **Notificação primária**: SSH → VPS → Evolution API (WhatsApp)
- **Notificação fallback**: Slack DM (quando SSH indisponível, ex.: container remoto)
- **Slack IDs dos closers**:
  - Daniel Ian: `U0ADAK0C0FM`

## Passo a passo

### 1. Abrir run no banco

```sql
INSERT INTO task_executions (task_id, status, summary)
VALUES ('demo-distribuicao-closers', 'running', 'Iniciando distribuição de demos — próximos 15 dias')
RETURNING id;
```

Guarde o `id` retornado como `<run_id>`.

### 2. Buscar carga futura dos closers

```sql
SELECT closer, closer_email, COUNT(*) AS demos_futuros
FROM demo_atribuicoes
WHERE event_start >= NOW()
GROUP BY closer, closer_email
ORDER BY demos_futuros ASC;
```

### 3. Buscar event_ids já atribuídos (futuros)

```sql
SELECT event_id FROM demo_atribuicoes WHERE event_start >= NOW();
```

### 4. Listar demos no Google Calendar

Use `mcp__Google-Calendar__list_events` no calendário `recrutei.oficial@gmail.com`:
- `startTime`: agora (ISO 8601)
- `endTime`: agora + 15 dias
- `fullText`: `"DEMO"`
- `orderBy`: `startTime`
- `pageSize`: 50

Inclua também janela retroativa do dia atual para capturar demos ocorridas hoje mas ainda não registradas.

### 5. Identificar demos pendentes

Para cada evento do calendário:
- Se `event_id` já está nos IDs atribuídos → **pular**.
- Se o título **não** contém `DEMO` (case-insensitive) → **pular** (follow-ups, reuniões internas).
- Caso contrário → **demo pendente**.

### 6. Determinar closer e critério

Para cada demo pendente:

**a) Closer já no convite (prioridade máxima)**
Se algum attendee for `@recrutei.com.br` (exceto `recrutei.oficial@gmail.com`) → assign àquele closer.
`criterio = "closer_no_convite_calendario; {email} consta no evento; {contact_info}; evento {date}; atribuído por demo-distribuicao-closers em {today}"`

**b) Sem closer no convite → menor carga futura**
Escolha o closer com menor `demos_futuros` (desempate: quem recebeu demo há mais tempo).
`criterio = "menor_carga_futura; sem closer no convite; {contact_info}; {carga_snapshot}; evento {date}; atribuído por demo-distribuicao-closers em {today}"`

Extraia do evento:
- `empresa`: título da empresa ou domínio do site
- `vagas_mes`: campo "Quantas vagas por mês?" da descrição (se presente)
- `site`: URL do site confirmado na descrição (campo "Confirme o site")
- Contato: nome + e-mail + telefone da descrição HTML

### 7. Inserir atribuições no banco

```sql
INSERT INTO demo_atribuicoes
  (event_id, event_summary, event_start, empresa, vagas_mes, site,
   closer, closer_email, criterio, notificado, task_execution_id)
VALUES (...)
ON CONFLICT DO NOTHING
RETURNING id, event_id, closer;
```

Para demos retroativas (já ocorreram), inclua `"; evento {date} (já ocorreu)"` no critério e defina `notificado = false`.

### 8. Enviar notificações

**Apenas para demos FUTURAS** (event_start > NOW()).

#### Opção A — WhatsApp via SSH (produção)

```bash
ssh user@VPS_HOST \
  'curl -s -X POST http://localhost:8080/message/sendText/INSTANCE \
    -H "apikey: APIKEY" \
    -H "Content-Type: application/json" \
    -d "{\"number\":\"55PHONE\",\"text\":\"MENSAGEM\"}"'
```

Variáveis necessárias (env do container): `VPS_HOST`, `VPS_USER`, `EVOLUTION_INSTANCE`, `EVOLUTION_APIKEY`.

Mensagem padrão:
```
🎯 *Nova demo atribuída — {DATA_BRT}*

*{SUMMARY}*

📅 {DATA_BRT}
🏢 {EMPRESA}
👤 {CONTATO} — {EMAIL_CONTATO} — {TELEFONE_CONTATO}
🌐 {SITE}
📊 {VAGAS_MES} vagas/mês (se disponível)

_Atribuído por demo-distribuicao-closers em {TODAY}_
```

#### Opção B — Slack DM (fallback quando SSH indisponível)

Use `mcp__Slack__slack_send_message` com `channel_id = SLACK_USER_ID_DO_CLOSER`.

IDs Slack conhecidos:
- Daniel: `U0ADAK0C0FM`
- (Adicionar os demais conforme descobertos via `mcp__Slack__slack_search_users`)

Formato da mensagem: tabela markdown com data, empresa, contato, site, critério e nota de fallback.

#### Marcar como notificado

```sql
UPDATE demo_atribuicoes
SET notificado = true,
    criterio = criterio || '; notificado via {CANAL} em {TIMESTAMP}'
WHERE id = <atribuicao_id>;
```

### 9. Fechar run no banco

```sql
UPDATE task_executions
SET
  status        = 'success',   -- ou 'partial' se houver falhas, 'skipped' se 0 novas
  finished_at   = NOW(),
  duration_ms   = EXTRACT(EPOCH FROM (NOW() - started_at))::int * 1000,
  summary       = '<resumo_1_linha>',
  metrics       = '{...}'::jsonb,  -- ver campos abaixo
  artifacts     = '{...}'::jsonb,
  errors        = '[]'::jsonb
WHERE id = <run_id>;
```

**Campos de `metrics`**:
```json
{
  "janela_dias": 15,
  "data_busca": "YYYY-MM-DD",
  "demos_encontradas": N,
  "demos_distribuidas": N,
  "demos_retroativas": N,
  "demos_futuras_novas": N,
  "notificacoes_enviadas": N,
  "canal_notificacao": "whatsapp_ssh | slack_dm_fallback | n_a_sem_novos",
  "whatsapp_ssh": "ok | indisponivel_ambiente_remoto",
  "falhas": N,
  "breakdown_por_closer": {"Camila": N, "Amanda": N, "Daniel": N, "Murilo": N}
}
```

## Regras críticas

1. **Nunca duplicar**: use `ON CONFLICT DO NOTHING` — o `event_id` pode aparecer duplicado no calendário (eventos editados/replicados).
2. **Não notificar demos retroativas**: eventos que já ocorreram não recebem WhatsApp/Slack.
3. **Ignorar FOLLOW-UPs** que não contenham `DEMO` no título.
4. **Paulo só recebe demos excepcionais**: nunca inclua Paulo na rotação automática de menor carga.
5. **Sempre fechar o run**: mesmo em caso de erro total, atualizar `task_executions` com `status = 'failed'` e os erros em `errors`.

## Resultado esperado

```
demo-distribuicao-closers | success
N demos distribuídas | M notificações enviadas
Carga atual: Camila=X, Amanda=X, Daniel=X, Murilo=X
```
