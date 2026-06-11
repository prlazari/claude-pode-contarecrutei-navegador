---
name: demo-distribuicao-closers
description: >-
  Distribui demos pendentes do Google Calendar para os closers da Recrutei
  com base em disponibilidade e carga. Envia notificação WhatsApp via SSH na
  Evolution API no VPS. Grava tudo em public.demo_atribuicoes e
  public.task_executions. Use quando o usuário pedir para distribuir demos,
  atribuir closers, ou rodar a rotina "demo-distribuicao-closers".
---

# Rotina: Distribuição de Demos para Closers

Atribui eventos `[DEMO]` do Google Calendar a closers da Recrutei, notifica
via WhatsApp (Evolution API / SSH) e registra tudo no Supabase.

## Pré-requisitos no ambiente

```
SUPABASE_KEY=...         # service-role do projeto vkvutasbuvmbhdbiwrzh
VPS_SSH_HOST=...         # IP ou hostname do VPS com a Evolution API
VPS_SSH_USER=...         # usuário SSH (ex.: ubuntu)
VPS_SSH_KEY_PATH=...     # caminho da chave privada (ex.: ~/.ssh/id_recrutei)
EVOLUTION_API_URL=...    # URL interna da API (ex.: http://localhost:8080)
EVOLUTION_INSTANCE=...   # nome da instância Evolution (ex.: recrutei)
EVOLUTION_API_KEY=...    # chave da API Evolution
```

Números WhatsApp dos closers (configurar como env vars ou dict fixo no skill):

| Closer  | E-mail                          | WhatsApp (55 + DDD + número) |
|---------|---------------------------------|------------------------------|
| Murilo  | murilo.correa@recrutei.com.br   | (configurar)                 |
| Amanda  | amanda.maria@recrutei.com.br    | (configurar)                 |
| Camila  | camila.carvalho@recrutei.com.br | (configurar)                 |
| Daniel  | daniel.ian@recrutei.com.br      | (configurar)                 |
| Paulo   | paulo@recrutei.com.br           | (configurar)                 |

## Fluxo principal

### 1. Buscar eventos pendentes no Google Calendar

Use `mcp__Google-Calendar__list_events` com:
- `fullText`: `DEMO`
- `startTime`: agora (ISO 8601 com timezone -03:00)
- `endTime`: agora + 30 dias
- `orderBy`: `startTime`
- `pageSize`: 50

Filtrar apenas eventos com `status = confirmed` e `summary` contendo `[DEMO`
(case-insensitive). Ignorar eventos com `FOLLOW` no título.

### 2. Verificar o que já está atribuído

```sql
SELECT DISTINCT event_id FROM public.demo_atribuicoes
WHERE event_start >= now();
```

Ignorar qualquer event_id que já esteja nessa lista. **Nunca criar duplicata.**

### 3. Detectar duplicatas de horário

Dois eventos com mesmo `startTime` e mesmo cliente (mesmo email de cliente
nos attendees) → registrar apenas um. Incluir no `criterio` do registro:
`ATENÇÃO: evento duplicado detectado ({outro_event_id}, mesmo horário) —
apenas este registrado`.

### 4. Determinar o closer — regras em ordem de prioridade

**P1 — calendar_attendee**: se um dos emails do tipo
`@recrutei.com.br` (exceto `recrutei.oficial@gmail.com`) estiver nos
`attendees` do evento → esse é o closer. Registrar:
`calendar_attendee; {email} consta no evento`.

**P2 — continuidade_conta**: se o mesmo `event_summary` / empresa já tiver
um registro anterior em `demo_atribuicoes` → atribuir ao mesmo closer.
Registrar: `continuidade_conta; {closer} realizou demo anterior com
{empresa} em {data} ({event_id anterior})`.

**P3 — balanceamento_carga**: contar demos futuras por closer
(`event_start > now()` em `demo_atribuicoes`). Atribuir ao de menor carga.
Em empate, usar menor total histórico. Registrar:
`balanceamento_carga; {closer} com menor carga futura ({N} demos)`.

### 5. Montar o campo `criterio`

Um texto livre com todos os dados relevantes separados por `;`:
- Regra usada (P1/P2/P3)
- Email e nome do cliente (extraído da `description` do evento: campo
  **Reservado por** → nome, email, telefone)
- Site, empresa, vagas/mês, funcionários (quando disponível na description)
- Se é segunda demo (`[DEMO 2` ou `2 TIME` no summary)
- `evento {YYYY-MM-DD}`
- `atribuído por demo-distribuicao-closers em {YYYY-MM-DD}`

### 6. Inserir em `public.demo_atribuicoes`

```sql
INSERT INTO public.demo_atribuicoes (
  event_id, event_summary, event_start, empresa,
  closer, closer_email, criterio, notificado
) VALUES (
  '{event_id}', '{summary}', '{start ISO}', '{empresa}',
  '{closer_nome}', '{closer_email}', '{criterio}', false
);
```

`empresa` = extraído da `description` (campo "Qual nome da sua empresa?" ou
parte do summary após `+`).

### 7. Enviar notificação WhatsApp via SSH → Evolution API

Para cada nova atribuição:

```bash
ssh -i $VPS_SSH_KEY_PATH -o StrictHostKeyChecking=no \
    $VPS_SSH_USER@$VPS_SSH_HOST \
    "curl -s -X POST $EVOLUTION_API_URL/message/sendText/$EVOLUTION_INSTANCE \
     -H 'Content-Type: application/json' \
     -H 'apikey: $EVOLUTION_API_KEY' \
     -d '{
       \"number\": \"{whatsapp_closer}\",
       \"text\": \"🎯 *Nova demo atribuída!*\n\n*Empresa:* {empresa}\n*Data:* {data_br} às {hora_br}\n*Cliente:* {nome_cliente}\n*Contato:* {email_cliente} | {telefone_cliente}\n*Site:* {site}\n*Meet:* {conferenceUrl}\n\n_Atribuído via distribuição automática_\"
     }'"
```

Se SSH falhar:
- Tentar fallback via Slack DM usando `mcp__Slack__slack_send_message` para o canal DM do closer (buscar por `mcp__Slack__slack_search_users` com o email do closer).
- Registrar no `criterio`: `NOTIFICADO via Slack DM (WhatsApp/Evolution indisponível) em {data}` ou `NOTIFICADO via WhatsApp em {data}`.

Após notificação bem-sucedida (qualquer canal):
```sql
UPDATE public.demo_atribuicoes SET notificado = true WHERE id = {id};
```

### 8. Telemetria obrigatória

Ao final, inserir em `public.task_executions`:

```sql
INSERT INTO public.task_executions (
  task_id, status, summary, metrics, artifacts, errors
) VALUES (
  'demo-distribuicao-closers',
  '{success|partial|skipped}',
  '{N} demos atribuídas; {N} notificadas via WhatsApp; {N} via Slack fallback',
  '{"demos_novas": N, "demos_ja_atribuidas": N,
    "whatsapp_enviados": N, "slack_fallback": N,
    "falhas": N}',
  '{"event_ids_novos": [...], "ids_atribuicoes": [...]}',
  '[{"code":"...", "msg":"..."}]'  -- vazio se tudo ok
);
```

Status:
- `success` → todas as demos notificadas com sucesso
- `partial` → pelo menos 1 notificação falhou
- `skipped` → sem demos novas para atribuir

## Regras críticas

1. **Nunca duplicar**: checar `event_id` antes de inserir.
2. **Não reatribuir** demos já notificadas — apenas registrar discrepância.
3. **Prioridade de notificação**: WhatsApp > Slack DM. Se ambos falham, registrar como erro.
4. **Duplicatas de horário**: registrar apenas uma; anotar no `criterio`.
5. **Eventos passados**: não processar eventos com `event_start < now()`.
6. **Paulo**: atribuir apenas se for `calendar_attendee` — não incluir no balanceamento automático.

## Detecção de discrepâncias calendar vs DB

Se um evento JÁ atribuído tiver um closer diferente do `calendar_attendee`
atual → registrar no log (campo `errors` do `task_executions`) mas **não**
reatribuir automaticamente. Exemplo:
```json
{"code": "CALENDAR_MISMATCH",
 "msg": "event {id}: DB={closer_db}, calendar attendee={email_calendar}"}
```

## Exemplo de mensagem WhatsApp

```
🎯 *Nova demo atribuída!*

*Empresa:* Pellenz
*Data:* 11/06 às 10:30 (BRT)
*Cliente:* Fabiana Marchesi
*Contato:* fabiana.marchesi@pellenz.com.br | 54 99607-8980
*Site:* pellenz.com.br
*Meet:* https://meet.google.com/imw-soxc-jdg

_Atribuído via distribuição automática_
```

## Verificar se está no ar

```sql
SELECT started_at, status, metrics, summary
FROM public.task_executions
WHERE task_id = 'demo-distribuicao-closers'
ORDER BY started_at DESC
LIMIT 5;
```

## Diagnóstico de falhas comuns

| Sintoma | Causa provável | Correção |
|---------|---------------|----------|
| `SSH_UNAVAILABLE` | Sem chaves SSH no ambiente | Adicionar `VPS_SSH_KEY_PATH` e chave no environment |
| `EVOLUTION_ERROR` | API Evolution offline ou instância errada | Checar `EVOLUTION_INSTANCE` e status do VPS |
| `CALENDAR_MISMATCH` | Closer adicionado ao evento após atribuição | Revisão manual; reatribuir se necessário |
| `DUPLICATE_EVENT` | Dois eventos para o mesmo horário/cliente | Apenas um registrado — verificar qual está correto no Google Calendar |
