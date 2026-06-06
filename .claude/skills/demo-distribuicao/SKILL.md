---
name: demo-distribuicao
description: >-
  Distribui automaticamente demos pendentes do Google Calendar para closers da
  Recrutei. Identifica closers disponíveis, faz balanceamento de carga,
  insere atribuições no Supabase e envia notificação WhatsApp via Evolution API
  (SSH ao VPS). Use quando o usuário pedir para distribuir demos, atribuir
  closers, rodar a rotina "demo-distribuicao" ou enviar notificações de demo.
---

# Rotina: Distribuição Automática de Demos

Atribui eventos **[DEMO]** do Google Calendar (recrutei.oficial@gmail.com) a closers,
registra em `public.demo_atribuicoes` (Supabase) e notifica via WhatsApp (Evolution API)
ou fallback Slack DM.

A parte determinística (WhatsApp via SSH, log de execução) fica em
`python -m demo_distribuicao.cli`. Todo raciocínio (qual evento é novo, qual closer
recebe, qual mensagem formatar) é seu.

## Pré-requisitos

```bash
# .env (ou variáveis de ambiente exportadas)
SUPABASE_KEY="..."           # service-role do projeto claude-rotinas-log
EVOLUTION_VPS_HOST="..."     # IP/hostname do VPS com Evolution API
EVOLUTION_VPS_USER="root"    # (padrão: root)
EVOLUTION_VPS_PORT="22"      # (padrão: 22)
EVOLUTION_VPS_KEY_PATH="~/.ssh/id_rsa"
EVOLUTION_API_KEY="..."      # apikey do Evolution
EVOLUTION_INSTANCE="..."     # nome da instância (ex: recrutei)
EVOLUTION_API_PORT="8080"    # (padrão: 8080)
# WhatsApp dos closers (E.164 sem +, ex: 5511999998888)
CLOSER_WHATSAPP_CAMILA="..."
CLOSER_WHATSAPP_MURILO="..."
CLOSER_WHATSAPP_DANIEL="..."
CLOSER_WHATSAPP_AMANDA="..."
```

## Passo a passo

### 1. Buscar eventos DEMO no calendário

Use `mcp__Google-Calendar__list_events` com:
- `calendarId` = `recrutei.oficial@gmail.com` (ou omita para usar o principal)
- `startTime` = hoje 00:00 BRT (converta para UTC)
- `endTime` = 14 dias à frente
- `fullText` = `DEMO`
- `orderBy` = `startTime`
- `pageSize` = 50

Filtre apenas eventos com `[DEMO` ou `DEMO` em maiúsculas no `summary` e
`status != "cancelled"`.

### 2. Buscar event_ids já atribuídos no Supabase

```sql
SELECT event_id FROM demo_atribuicoes
WHERE event_start >= '<hoje 00:00 UTC>';
```

Use `mcp__Supabase__execute_sql` com `project_id = "vkvutasbuvmbhdbiwrzh"`.

Evento cujo `id` já está nessa lista → **pule** (já foi atribuído).

### 3. Para cada evento novo (não atribuído)

#### 3a. Determinar o closer

Ordem de prioridade:

1. **Pré-atribuição pelo título** — nome de closer no título (ex: `[DEMO] MURILO + …`).
   Criterio: `calendar_pre_assigned; nome 'Murilo' no título`

2. **Attendee é closer** — e-mail de closer nos attendees do evento.
   Criterio: `calendar_attendee; murilo.correa@recrutei.com.br já no evento`

3. **Balanceamento de carga** — consulte a carga do período:
   ```sql
   SELECT closer, COUNT(*) as n
   FROM demo_atribuicoes
   WHERE event_start >= '<início da semana do evento>'
     AND event_start < '<fim da semana do evento>'
   GROUP BY closer;
   ```
   Escolha o closer com menor `n`. Em empate, use esta ordem: Camila → Murilo → Daniel → Amanda.
   Criterio: `balanceamento_carga; Camila menor carga no período (2 demos)`

#### 3b. Extrair dados do lead

Do description e attendees do evento, tente extrair:
- `lead_phone` — primeiro número de telefone encontrado
- `lead_email` — e-mail do lead (não-closer, não recrutei.oficial)
- `empresa` — nome da empresa (campo "Qual nome da sua empresa?" ou derivado do título)
- `vagas_mes` — campo "Quantas vagas por mês?"
- `meet_link` — `event.conferenceUrl`

#### 3c. Inserir atribuição no Supabase

```sql
INSERT INTO demo_atribuicoes
  (event_id, event_summary, event_start, empresa, vagas_mes,
   closer, closer_email, criterio, notificado)
VALUES
  ('<id>', '<summary>', '<start ISO>', '<empresa>', '<vagas_mes>',
   '<closer_name>', '<closer_email>', '<criterio>', false)
RETURNING id;
```

Guarde o `id` retornado como `atribuicao_id`.

### 4. Enviar notificação WhatsApp

#### 4a. Formatar a mensagem

```bash
python -m demo_distribuicao.cli format-message \
  --closer "Murilo" \
  --empresa "Apsen" \
  --event-start-brt "10/06/2026 09:30" \
  --lead-phone "11947787927" \
  --lead-email "emerson.santos@apsen.com.br" \
  --vagas-mes "10-15" \
  --meet-link "https://meet.google.com/..."
```

Capture o stdout como `mensagem`.

#### 4b. Enviar via Evolution API/SSH

O número do closer vem da variável de ambiente correspondente
(ex: `CLOSER_WHATSAPP_MURILO`). Consulte `demo_distribuicao/config.py`.

```bash
python -m demo_distribuicao.cli send-whatsapp \
  --phone "$CLOSER_WHATSAPP_MURILO" \
  --message "<mensagem>"
```

Saída JSON: `{"success": true/false, ...}`

#### 4c. Atualizar `notificado` e `criterio`

Se `success == true`:
```sql
UPDATE demo_atribuicoes
SET notificado = true,
    criterio = criterio || '; NOTIFICADO via WhatsApp em <data>'
WHERE id = <atribuicao_id>;
```

Se `success == false` → tente **Slack DM** via `mcp__Slack__slack_send_message`
(canal `@closer_email` ou DM buscado via `slack_search_users`).
Depois atualize criterio com `; NOTIFICADO via Slack DM (WhatsApp/Evolution indisponível) em <data>`.

### 5. Qualificação IA (opcional, se tempo disponível)

Se houver dados suficientes (empresa + setor), adicione `qualificacao_ia` à linha:
```sql
UPDATE demo_atribuicoes
SET qualificacao_ia = '<texto>', enriquecido_em = now(), enriquecido_por = 'demo-distribuicao (claude)'
WHERE id = <atribuicao_id>;
```

### 6. Log de execução (obrigatório)

```bash
python -m demo_distribuicao.cli log-execution \
  --status "success|partial|skipped|failed" \
  --summary "N demos atribuídos (closers: X, Y). N notificações via WhatsApp. Período: Jun 9–15." \
  --metrics '{"demos_verificados":N,"demos_novos":N,"atribuicoes_feitas":N,"notificacoes_whatsapp":N,"notificacoes_slack":N,"falhas":N}' \
  --artifacts '{"event_ids":["..."],"atribuicao_ids":[...]}' \
  --errors '[]'
```

Status:
- `success` — tudo atribuído e notificado
- `partial` — alguma falha na notificação (mas atribuições gravadas)
- `skipped` — nenhum demo novo encontrado
- `failed` — erro crítico impediu a execução

## Regras de negócio

1. **Nunca reatribuir** — evento já em `demo_atribuicoes` → pule, mesmo que `notificado=false`.
   Para reenviar notificação, trate como tarefa separada.
2. **Eventos cancelados** — `status = "cancelled"` no Calendar → ignore.
   Se já estiver no DB e aparecer cancelado, apenas note no log (não delete).
3. **Demo interna** — e-mail do lead contém `@recrutei.com.br` → atribua normalmente,
   mas adicione `; DEMO_INTERNA` no criterio e não envie WhatsApp.
4. **Closer ausente** — se closer pré-atribuído por título/attendee estiver fora
   dos 4 ativos (Camila, Murilo, Daniel, Amanda), use balanceamento de carga.
5. **Capacidade máxima** — `max_demos_semana = 10` por closer. Se todos atingiram,
   atribua ao de menor carga mesmo assim e adicione `; CARGA_ALTA` no criterio.

## Closers ativos

| Nome   | E-mail                          | Env var WhatsApp              |
|--------|---------------------------------|-------------------------------|
| Camila | camila.carvalho@recrutei.com.br | `CLOSER_WHATSAPP_CAMILA`      |
| Murilo | murilo.correa@recrutei.com.br   | `CLOSER_WHATSAPP_MURILO`      |
| Daniel | daniel.ian@recrutei.com.br      | `CLOSER_WHATSAPP_DANIEL`      |
| Amanda | amanda.maria@recrutei.com.br    | `CLOSER_WHATSAPP_AMANDA`      |

## Tabela `demo_atribuicoes` — campos relevantes

| Campo            | Tipo    | Descrição                                              |
|------------------|---------|--------------------------------------------------------|
| event_id         | text PK | ID do evento Google Calendar                           |
| event_summary    | text    | Título do evento                                       |
| event_start      | timestamptz | Data/hora do evento                               |
| empresa          | text    | Nome da empresa do lead                                |
| vagas_mes        | text    | Vagas/mês declaradas pelo lead                         |
| closer           | text    | Primeiro nome do closer (ex: "Murilo")                 |
| closer_email     | text    | E-mail do closer                                       |
| criterio         | text    | Raciocínio + log de notificação                        |
| atribuido_em     | timestamptz | default now()                                     |
| notificado       | bool    | true após notificação bem-sucedida                     |
| qualificacao_ia  | text    | Análise de fit gerada pela IA                          |
| enriquecido_em   | timestamptz | Quando qualificacao_ia foi gravada                |
| enriquecido_por  | text    | "demo-distribuicao (claude)"                           |

## Exemplo de saída esperada

```
✅ 2 demos atribuídos e notificados via WhatsApp.
⚠️  1 demo atribuído, WhatsApp falhou → Slack DM enviado (Murilo).
📋 Resumo:
  - Apsen (Jun 10 09:30) → Murilo | criterio: calendar_attendee
  - Empresa XYZ (Jun 12 14:00) → Camila | criterio: balanceamento_carga (2 demos)
  - Empresa ABC (Jun 12 15:30) → Daniel | criterio: calendar_pre_assigned (nome no título)
📊 Carga atual (semana Jun 9–15): Daniel 1 | Amanda 2 | Camila 2 | Murilo 2
```
