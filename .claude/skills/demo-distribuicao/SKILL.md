# Skill: demo-distribuicao

Distribui automaticamente demos do Google Calendar para closers da Recrutei,
envia notificação WhatsApp via Evolution API (SSH ou HTTPS) e registra tudo
no Supabase `claude-rotinas-log`.

## Quando usar

Ativada por pedidos como:
- "distribua os demos para os closers"
- "rode a distribuição de demos"
- "atribua os demos de hoje/esta semana"
- "verifique e notifique demos pendentes"

## Closers ativos

| Nome    | Email                              | Slack ID        | WhatsApp env                |
|---------|------------------------------------|------------------|-----------------------------|
| Camila  | camila.carvalho@recrutei.com.br    | U0ADH1080SE      | CLOSER_WHATSAPP_CAMILA      |
| Daniel  | daniel.ian@recrutei.com.br         | U0ADAK0C0FM      | CLOSER_WHATSAPP_DANIEL      |
| Amanda  | amanda.maria@recrutei.com.br       | U07JELRS6UV      | CLOSER_WHATSAPP_AMANDA      |
| Murilo  | murilo.correa@recrutei.com.br      | U01CBCV9B0T      | CLOSER_WHATSAPP_MURILO      |
| Paulo   | paulo@recrutei.com.br              | UMZ32NP1B        | CLOSER_WHATSAPP_PAULO       |

Paulo está marcado `active: False` — não recebe demos novas, apenas follow-ups já atribuídos.

## Fluxo de execução

### Passo 1 — Buscar demos no Google Calendar

Use o MCP `mcp__Google-Calendar__list_events` para buscar eventos com `fullText=DEMO`
no intervalo hoje até +14 dias. Salve o resultado em `/tmp/events_demo.json`.

Exemplo de janela:
```
startTime = hoje às 00:00 BRT
endTime   = hoje + 14 dias às 23:59 BRT
```

Formato do arquivo (lista de eventos):
```json
[
  {
    "id": "eventid123",
    "summary": "[DEMO] Recrutei + empresa",
    "start": {"dateTime": "2026-06-10T09:30:00-03:00"},
    "attendees": [{"email": "camila.carvalho@recrutei.com.br"}, ...],
    "description": "...",
    ...
  }
]
```

### Passo 2 — Rodar a distribuição

```bash
set -a && source .env && set +a
python -m demo_distribuicao.cli distribute --events-json /tmp/events_demo.json
```

Saída JSON: `novas_atribuicoes`, `notificados_whatsapp`, `notificados_slack`, `falhas`, `breakdown`.

### Passo 3 — Verificar notificações pendentes (opcional)

Se houver atribuições com `notificado=false` no futuro:
```bash
python -m demo_distribuicao.cli notify-pending
```

### Passo 4 — Slack DM como fallback (quando CLI reportar falha)

Se o CLI reportar `notificados_slack=0` e WhatsApp falhou, use o MCP Slack
(`mcp__Slack__slack_send_message`) para enviar DM diretamente usando o Slack ID
da tabela de closers acima. Chame `mark_notified` atualizando `notificado=true`
via Supabase execute_sql.

## Regras de atribuição

1. **calendar_attendee** — email do closer já está nos attendees do evento → atribui esse closer.
2. **balanceamento_carga** — nenhum closer no convite → atribui o closer com menos demos futuras.
3. **Idempotência** — event_ids já registrados em `demo_atribuicoes` são ignorados (re-run seguro).
4. **Paulo é passivo** — não entra no balanceamento automático.

## Notificação WhatsApp (Evolution API)

Configurar no `.env`:
```
VPS_HOST=ip.do.vps
VPS_USER=root
VPS_SSH_KEY=/caminho/para/chave_privada
EVOLUTION_API_URL=http://localhost:8080   # ou URL pública se exposta
EVOLUTION_API_KEY=sua_chave_evolution
EVOLUTION_INSTANCE=recrutei
CLOSER_WHATSAPP_CAMILA=5511XXXXXXXXX
CLOSER_WHATSAPP_DANIEL=5511XXXXXXXXX
CLOSER_WHATSAPP_AMANDA=5511XXXXXXXXX
CLOSER_WHATSAPP_MURILO=5511XXXXXXXXX
```

Se `VPS_HOST` for vazio mas `EVOLUTION_API_URL` for uma URL pública, usa HTTPS direto.

## Conferir carga atual

```bash
python -m demo_distribuicao.cli check-load
```

## Logs

Todos os runs são gravados em `public.task_executions` (Supabase `claude-rotinas-log`),
task_id=`demo-distribuicao-closers`.
