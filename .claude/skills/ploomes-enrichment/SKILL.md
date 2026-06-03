---
name: ploomes-enrichment
description: >-
  Preenche campos de qualificação de leads no CRM Ploomes via pesquisa web +
  BrasilAPI. Opera por deal único ou em lote (por etapa, closer ou últimos N
  dias). Use quando o usuário pedir para enriquecer/qualificar empresas,
  preencher campos de contato/deal no Ploomes, ou rodar a rotina
  "ploomes-enrichment".
---

# Rotina: Enriquecimento de Leads no Ploomes

Preenche campos de qualificação de empresas no Ploomes combinando **pesquisa
web** (feita por você, o Claude) com dados determinísticos (**BrasilAPI**, CSV
local de clientes) e grava **telemetria** no Supabase.

As partes determinísticas (chamadas à API Ploomes, BrasilAPI, cases via CSV,
cálculo de vagas/mês, telemetria) estão na CLI
`python -m ploomes_enrichment.cli`. A pesquisa web é sua.

## Pré-requisitos

```bash
export PLOOMES_API_KEY="..."   # header User-Key em toda chamada Ploomes
export SUPABASE_KEY="..."      # service-role do projeto claude-rotinas-log (telemetria)
# opcional: CASES_CSV_PATH se o CSV não estiver no caminho padrão
pip install -r requirements.txt
```

## Modos de uso (escolha o filtro)

| Modo            | Comando                                                                 |
|-----------------|-------------------------------------------------------------------------|
| Deal único      | `list-deals --deal-id {id}`                                             |
| Lote por etapa  | `list-deals --stage-ids 1,2,3` (usa PipelineId 40023569, StatusId 1)    |
| Lote por closer | `list-deals --stage-ids 1,2,3 --owner-id {id}`                          |
| Últimos N dias  | `list-deals --last-days 7 --date-field create` (ou `update`)            |

## Fluxo por empresa

Para **cada deal** retornado:

1. **Carregue o contato e veja o que já está preenchido** (nunca sobrescreva):
   ```bash
   python -m ploomes_enrichment.cli get-contact --contact-id {ContactId}
   ```
   O campo `filled` diz quais campos já têm valor. **Só pesquise o que está
   faltando.**

2. **CNPJ → BrasilAPI** (se faltar `cnpj`/`razao_social`/`nome_real`):
   - Descubra o CNPJ (web) se não houver. Depois:
   ```bash
   python -m ploomes_enrichment.cli cnpj --cnpj "{cnpj}"
   ```
   - Isso devolve `razao_social`, `nome_real` (fantasia) e `setor` via CNAE.
   - ⚠️ CNPJ vai para `Register`, **nunca** o campo `CNPJ` (read-only).

3. **Pesquisa web** (use WebSearch/WebFetch) para os campos faltantes:
   - `site` → site oficial da empresa
   - `linkedin` → URL do LinkedIn da empresa
   - `portal_vagas` → **siga a ordem de fallback**: gupy → solides → inhire →
     pandape → quickin → /carreiras → /trabalhe-conosco → linkedin/jobs
   - `resumo_negocios` → resumo do negócio (**máx. 250 chars**)
   - `noticias_ia` → notícias recentes / uso de IA (**máx. 250 chars**)
   - `ultimas_vagas` → últimas vagas abertas (**máx. 250 chars**)

4. **Vagas/mês**: conte o total de vagas abertas no portal e calcule:
   ```bash
   python -m ploomes_enrichment.cli vagas-mes --total {total_vagas_abertas}
   ```
   Retorna `vagas_mes` (= total ÷ 3) e o `tag_id` da faixa.

5. **Cases úteis** (CSV local, mesmo setor, 2 maiores NPS, exclui "Contrato
   Vencido"):
   ```bash
   python -m ploomes_enrichment.cli cases --setor "{setor/CNAE}"
   ```

6. **Atualize o contato** (a CLI preserva OtherProperties existentes e pula
   campos já preenchidos):
   ```bash
   python -m ploomes_enrichment.cli update-contact --contact-id {id} \
     --updates '{"cnpj":"...","razao_social":"...","nome_real":"...",
                 "site":"...","linkedin":"...","portal_vagas":"...",
                 "resumo_negocios":"...","noticias_ia":"...",
                 "ultimas_vagas":"...","cases_uteis":"...","vagas_mes":10}'
   ```
   Rode antes com `--dry-run` para conferir o corpo do PATCH. Se vier
   `unresolved`, o GUID do campo não estava na lista (provável 403 no expand) —
   veja "Falha no expand" abaixo.

7. **Atualize o deal** (renomeia título "Empresa de X" e aplica tag de faixa):
   ```bash
   python -m ploomes_enrichment.cli update-deal --deal-id {id} \
     --vagas-mes 10 --new-title "{nome real da empresa}"
   ```
   `--new-title` só é aplicado se o título atual começa com "Empresa de ".

## Regras críticas (não negociáveis)

1. **Nunca sobrescrever** campo já preenchido — sempre cheque `filled` antes.
2. **Sempre reenviar as OtherProperties existentes** no PATCH (a CLI já faz
   isso; não monte PATCH manual).
3. **CNPJ sempre em `Register`**, nunca em `CNPJ`.
4. **`$expand=OtherProperties` pode dar 403** — a CLI faz fallback sem expand.
5. **Portal de vagas**: respeite a ordem de fallback.
6. **Vagas/mês = total de vagas abertas ÷ 3.**
7. **Cases**: só do CSV, Status ≠ "Contrato Vencido", 2 do mesmo setor com maior NPS.

### Falha no expand (403)

Se `get-contact` voltou sem `OtherProperties` (fallback ativado), os GUIDs dos
campos customizados não estão disponíveis e `update-contact` reportará
`unresolved`. Nesse caso, atualize só os campos **nativos** (`Register`,
`LegalName`, `Name`, `Website`) e registre os demais como falha na telemetria,
ou tente novamente o `get-contact` (o 403 costuma ser intermitente).

## Telemetria (obrigatória)

Ao final do run, grave **uma** linha em `public.task_executions`:

```bash
python -m ploomes_enrichment.cli telemetry \
  --metrics '{"empresas_processadas":N,"empresas_enriquecidas":N,
              "empresas_sem_dados":N,"campos_preenchidos":N,"falhas":N}' \
  --artifacts '{"deal_ids":[...],"contact_ids":[...]}' \
  --summary "resumo de 1 linha"
```

`task_id` é fixo (`ploomes-enrichment`) e o status é derivado das métricas
(success / partial / failed / skipped).

## Tags de vagas/mês (referência)

| Vagas/mês | TagId    | Vagas/mês | TagId    |
|-----------|----------|-----------|----------|
| 1–5       | 90007347 | 31–50     | 90007352 |
| 6–10      | 90007348 | 51–80     | 90007353 |
| 11–15     | 90007349 | 81–100    | 90007354 |
| 16–20     | 90007350 | +100      | 90007355 |
| 21–30     | 90007351 |           |          |
