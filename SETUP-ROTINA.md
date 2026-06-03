# Como colocar a rotina `ploomes-enrichment` no ar

Esta rotina é uma **skill do Claude Code** + toolkit determinístico. O código
já vive no repositório, mas para ela rodar **sozinha** (agendada) é preciso
criar um *scheduled task / automação* na interface do **Claude Code na web** —
isso **não** dá para fazer por código/CLI, só pela UI.

Passo a passo abaixo.

## 1. Pré-requisitos no environment

Ao criar/editar o environment do agendamento, configure:

**Variáveis de ambiente**
| Var | Valor |
|-----|-------|
| `PLOOMES_API_KEY` | sua chave (header `User-Key`) |
| `SUPABASE_KEY`    | service-role do projeto `claude-rotinas-log` (telemetria) |
| `CASES_CSV_PATH`  | (opcional) caminho do CSV de clientes, se diferente do padrão |

**Network policy** — precisa liberar os hosts:
- `public-api2.ploomes.com`
- `brasilapi.com.br`
- `vkvutasbuvmbhdbiwrzh.supabase.co`

> ⚠️ Sem o BrasilAPI no allowlist, o passo de CNPJ falha (foi o que aconteceu
> no ambiente de desenvolvimento).

## 2. Criar o scheduled task

Na sessão de **Rotinas** (onde estão `daily-routines-summary` etc.), crie uma
nova automação apontando para o repositório
`prlazari/claude-pode-contarecrutei-navegador`, com o schedule desejado
(ex.: diário 08:00).

Doc oficial: https://code.claude.com/docs/en/claude-code-on-the-web

## 3. Prompt da rotina (cole como instrução do agendamento)

```
Rode a rotina ploomes-enrichment para os deals criados nos últimos 1 dia
(PipelineId 40023569, StatusId 1). Para cada deal: carregue o contato, veja
o que já está preenchido (nunca sobrescreva), enriqueça os campos faltantes
via pesquisa web + BrasilAPI, atualize contato e deal seguindo as regras
críticas do SKILL.md, e ao final grave a telemetria obrigatória em
public.task_executions (task_id = ploomes-enrichment).
```

Ajuste o filtro conforme o modo desejado:

| Modo            | Trecho do prompt                                              |
|-----------------|--------------------------------------------------------------|
| Deal único      | "para o deal {id}"                                           |
| Lote por etapa  | "para os deals nas etapas {ids}"                            |
| Lote por closer | "...nas etapas {ids} do closer {owner_id}"                  |
| Últimos N dias  | "para os deals criados (ou atualizados) nos últimos N dias" |

## 4. Verificar se está no ar

Depois do primeiro run agendado, confira o log:

```sql
select started_at, status, metrics, summary
from public.task_executions
where task_id = 'ploomes-enrichment'
order by started_at desc
limit 5;
```

Se aparecerem linhas com `task_id = 'ploomes-enrichment'`, a rotina está
rodando e gravando telemetria. Enquanto não houver nenhuma linha, ela **ainda
não está no ar** — só o código existe.

## Importante: por que precisa ser scheduled task do Claude (e não cron)

A rotina depende de **pesquisa web feita pelo Claude** (site, LinkedIn, portal
de vagas, notícias, vagas). Um cron de Python puro **não** executa essa parte.
Por isso o agendamento tem que ser uma automação do Claude Code, que abre uma
sessão Claude e segue o `SKILL.md`.
