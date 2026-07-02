# Rotina Claude Code — Enriquecimento de Leads no Ploomes

> Este repositório também contém a skill `demo-distribuicao`
> (`.claude/skills/demo-distribuicao`), que distribui demos do calendário
> RECRUTEI entre os closers. Ver `.claude/skills/demo-distribuicao/SKILL.md`.

Preenche campos de qualificação de empresas no CRM **Ploomes** combinando
**pesquisa web** (conduzida pelo Claude Code) com dados determinísticos
(**BrasilAPI**, CSV local de clientes) e grava **telemetria** no Supabase
`claude-rotinas-log`. Opera por deal único ou em lote.

## Como rodar

Esta é uma **skill do Claude Code** (`.claude/skills/ploomes-enrichment`). No
Claude Code, peça algo como _"rode a rotina ploomes-enrichment para o deal X"_
ou _"enriqueça os leads da etapa Y"_. O Claude segue o `SKILL.md`: faz a
pesquisa web e chama a CLI determinística para tudo que toca a API.

### Configuração

```bash
cp .env.example .env      # preencha PLOOMES_API_KEY e SUPABASE_KEY
pip install -r requirements.txt
set -a && source .env && set +a
```

## CLI determinística

`python -m ploomes_enrichment.cli <subcomando>` — imprime JSON.

| Subcomando        | O que faz                                                        |
|-------------------|------------------------------------------------------------------|
| `list-deals`      | Lista deals por filtro (deal único / etapa / closer / N dias)    |
| `get-contact`     | Contato + OtherProperties + mapa `filled` (o que já está cheio)  |
| `cnpj`            | Consulta CNPJ na BrasilAPI (razão social, nome, CNAE/setor)      |
| `cases`           | 2 cases do mesmo setor, maior NPS, do CSV local                  |
| `vagas-mes`       | Calcula vagas/mês (÷3) e a tag de faixa                          |
| `update-contact`  | PATCH no contato preservando campos já preenchidos               |
| `update-deal`     | PATCH no deal: renomeia "Empresa de X" e aplica tag de vagas/mês |
| `telemetry`       | Grava o run em `public.task_executions`                          |

Use `--dry-run` em `update-contact`/`update-deal` para inspecionar o PATCH.

## Campos preenchidos

**Contato** (`PATCH /Contacts({id})`): `Register` (CNPJ), `LegalName` (razão
social), `Name` (nome real), `Website` (site), e OtherProperties: LinkedIn,
Portal de Vagas, Resumo de Negócios (250c), Notícias IA (250c), Últimas Vagas
(250c), Cases Úteis, Vagas/mês (DecimalValue).

**Deal** (`PATCH /Deals({id})`): renomeia título "Empresa de X" e aplica a tag
de faixa de vagas/mês (TagIds 90007347–90007355).

## Regras críticas

1. Nunca sobrescrever campo já preenchido (cheque `filled` antes).
2. Sempre reenviar as OtherProperties existentes no PATCH — a CLI já faz isso.
3. CNPJ sempre em `Register`, nunca no campo `CNPJ` (read-only).
4. `$expand=OtherProperties` pode dar 403 → fallback automático sem expand.
5. Portal de vagas: gupy → solides → inhire → pandape → quickin → /carreiras →
   /trabalhe-conosco → linkedin/jobs.
6. Vagas/mês = total de vagas abertas no portal ÷ 3.
7. Cases: só do CSV, Status ≠ "Contrato Vencido", 2 do mesmo setor com maior NPS.

## Segurança

- `.env` está no `.gitignore` — credenciais **não** são versionadas.
- As tabelas do projeto Supabase estão com **RLS desabilitado**. Considere
  habilitar e criar policies (veja observação no fim deste README).
