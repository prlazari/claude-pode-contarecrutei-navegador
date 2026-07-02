---
name: demo-distribuicao
description: >-
  Distribui demos agendadas no calendário RECRUTEI entre os closers,
  balanceando por menor carga nos últimos 30 dias, grava a atribuição em
  demo_atribuicoes (idempotente por event_id) e notifica o closer. Use
  quando o usuário pedir para distribuir/atribuir demos aos closers, rodar
  a rotina "demo-distribuicao", ou similar (demo-distribuicao-closers,
  distribuir-demos, distribuicao-demos — mesmo processo, nomes antigos).
---

# Rotina: Distribuição de Demos para Closers

Lê o calendário RECRUTEI, identifica demos `[DEMO]` sem closer atribuído,
atribui pelo critério de menor carga recente e notifica o closer. As partes
determinísticas (checagem de idempotência, escrita em `demo_atribuicoes`,
contagem de carga, envio de WhatsApp, telemetria) estão na CLI
`python -m demo_distribuicao.cli`. A leitura do calendário e a notificação
via Slack (fallback) são feitas por você, o Claude, via MCP.

## ⚠️ Bug histórico de deduplicação — leia antes de rodar

`public.demo_atribuicoes` **não tem constraint única em `event_id`**. Antes
desta skill existir, cada execução reimplementava a lógica do zero e
inseria uma linha nova mesmo quando o evento já tinha atribuição — o mesmo
evento acabou com 2-3 closers conflitantes em runs diferentes (555+ linhas
para ~11-20 demos únicas). Esta skill corrige isso **daqui para frente**:
`assign` sempre confere `check-assignment` antes de inserir. **Ela não
limpa retroativamente as linhas conflitantes já existentes** — isso exige
decisão humana (qual closer é o "dono" real de cada evento com histórico
conflitante). Ver query de diagnóstico no fim deste documento.

## Pré-requisitos

```bash
export SUPABASE_KEY="..."           # service-role do projeto claude-rotinas-log
# opcionais — WhatsApp via Evolution API (historicamente indisponível):
export EVOLUTION_API_URL="..."
export EVOLUTION_API_KEY="..."
export EVOLUTION_INSTANCE="..."
export CLOSER_PHONE_AMANDA="..."    # E.164, um por closer
export CLOSER_PHONE_CAMILA="..."
export CLOSER_PHONE_DANIEL="..."
export CLOSER_PHONE_MURILO="..."
pip install -r requirements.txt
```

## Fluxo

1. **Liste os eventos do calendário RECRUTEI** (`recrutei.oficial@gmail.com`)
   para os próximos ~16 dias (`list_events` do MCP Google-Calendar,
   `fullText: "DEMO"`).

2. **Filtre falsos-positivos**: mantenha só eventos cujo título comece com
   `[DEMO]`, `[DEMO RECRUTEI]` ou `[Demo]`. Descarte outros (ex.:
   `[BATE PAPO]`).

3. **Para cada evento**, confira se já tem atribuição:
   ```bash
   python -m demo_distribuicao.cli check-assignment --event-id {event_id}
   ```
   Se `existing` não é `null`, pule — já está atribuído, não notifique de
   novo (`notificado` já reflete o estado real).

4. **Para eventos sem atribuição**, atribua (a CLI escolhe o closer de
   menor carga internamente e é idempotente — se outra execução atribuiu
   entre o passo 3 e este, `assign` detecta e retorna a atribuição
   existente em vez de duplicar):
   ```bash
   python -m demo_distribuicao.cli assign \
     --event-id {event_id} --event-summary "{summary}" \
     --event-start {start_iso} --empresa "{empresa, se souber}"
   ```

5. **Notifique o closer** para cada atribuição nova (`new: true`):
   - Tente WhatsApp primeiro:
     ```bash
     python -m demo_distribuicao.cli send-whatsapp --closer {closer} \
       --message "Nova demo atribuída: {empresa} em {event_start}. {link_meet}"
     ```
   - Se `ok: false` (credenciais ausentes — é o caso mais comum hoje),
     **fallback Slack**: DM ao closer (procure o usuário por
     `closer_email` via `slack_search_users`) + uma linha resumida no canal
     `#resumo-demos`.
   - Depois de notificar por qualquer canal, marque:
     ```bash
     python -m demo_distribuicao.cli mark-notified --id {id da linha}
     ```

6. **Grave a telemetria** ao final (sempre, mesmo se não houve demo nova):
   ```bash
   python -m demo_distribuicao.cli telemetry \
     --metrics '{"eventos_calendario":N,"demos_novas":N,"demos_ja_atribuidas":N,"notificacoes_enviadas":N,"falhas":N}' \
     --summary "..."
   ```

## Regras críticas

1. **Nunca insira sem checar `check-assignment` primeiro** — é o que evita
   piorar o bug de duplicação.
2. Se todas as demos da janela já estão atribuídas e notificadas, **não há
   nada a fazer**: não escreva, não notifique de novo, apenas grave
   telemetria com `status: skipped` e um resumo curto.
3. WhatsApp indisponível é um bloqueador de infraestrutura (sem SSH/VPS
   neste ambiente), não um bug de código — não tente contornar tentando
   SSH direto; use o fallback Slack.
4. `criterio` deve registrar por que aquele closer foi escolhido (a CLI já
   preenche com a carga de cada closer no momento da decisão).

## Diagnóstico do histórico de duplicatas (não execute sem confirmar com o usuário)

```sql
select event_id, count(*) as linhas, array_agg(distinct closer) as closers_distintos
from public.demo_atribuicoes
group by event_id
having count(distinct closer) > 1
order by linhas desc;
```
