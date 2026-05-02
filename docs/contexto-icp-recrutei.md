# Planilha Paulo.xlsx — Modelo ICP Recrutei

> Fonte: https://docs.google.com/spreadsheets/d/1K98RrjPUn8uDA8Yp3A_xUrjEeA1lKi-j/edit

> Última atualização do arquivo: 2026-05-02

> Abas: Pesos, Legenda, Base , Dados por Segmento, Scoring Segmentos, Dashboard ICP, Legenda Individual, Pesos Individual, Scoring Individual, Análise ICP, ICP Conjunta


## Aba: Pesos

| dowlo | col2 | col3 | col4 | col5 |
| --- | --- | --- | --- | --- |
|  | Pesos das Dimensões do ICP — Editável |  |  |  |
|  | Grupo | Dimensão | Peso (%) | Lógica |
|  | Atração (30%) | % Vagas Ruins | 40 | Qualidade da atração. Scoring por FAIXAS FIXAS (ver aba Legenda). Quanto MENOR, melhor. |
|  | Receita (25%) | % do MRR Total | 20 | Concentração de receita (segmento) / Valor MRR (individual). Faixas com teto. Peso 20. |
|  | Escalabilidade (20%) | Nº de clientes | 0 | REMOVIDO — Não impacta mais o score. Variável desativada em Abr/2026. |
|  | Retenção (15%) | Healthscore Médio | 25 | Saúde do cliente. Scoring por FAIXAS FIXAS calibradas (ver Legenda). Quanto MAIOR, melhor. |
|  | Retenção (15%) | NPS Médio | 15 | Satisfação. Scoring por FAIXAS FIXAS calibradas para a base Recrutei (ver Legenda). 73% são 9.5+. |
|  | Eficiência (10%) | Ciclo mediano de vendas | 0 | Velocidade de fechamento. Faixas Fixas. Individual: herdado do Setor. Peso 5. |
|  | TOTAL |  | 100 |  |


## Aba: Legenda

| col1 | LEGENDA — Métodos de Scoring do ICP | col3 | col4 | col5 | col6 | col7 |
| --- | --- | --- | --- | --- | --- | --- |
|  | VISÃO GERAL DO MODELO |  |  |  |  |  |
|  | Modelo: | Scoring ICP por Faixas Fixas + Média Ponderada |  |  |  |  |
|  | Escala: | 0 a 10 para cada variável |  |  |  |  |
|  | Score Total: | Média ponderada dos scores individuais usando pesos da aba Pesos |  |  |  |  |
|  | Classificação: | ICP (≥ 7.0) \| Potencial (≥ 5.0 e < 7.0) \| Fora do ICP (< 5.0) |  |  |  |  |
|  | Última atualização: | Março 2026 |  |  |  |  |
|  | VARIÁVEIS E MÉTODOS DE SCORING |  |  |  |  |  |
|  | Variável | Status | Método | Direção | Peso Atual | Observação |
|  | Candidatos/Vaga | REMOVIDO | — | — | 0 | Removido do modelo. Não impacta o score. |
|  | % Vagas Ruins | ATIVO | Faixas Fixas | Menor = Melhor | 35 | Scoring por faixas percentuais (ver tabela abaixo). |
|  | ACV Médio | REMOVIDO | — | — | 0 | Removido do modelo. Não impacta o score. |
|  | % do MRR Total | ATIVO | Faixas Fixas (com teto) | Maior = Melhor | 20.0 | Market fit comprovado. 8 faixas granulares de <1% a ≥15% (ver tabela abaixo). |
|  | Nº de clientes | REMOVIDO | — | — | 0 | Removido do modelo em Abr/2026. Não impacta o score. |
|  | Healthscore Médio | ATIVO | Faixas Fixas | Maior = Melhor | 15.0 | Saúde do cliente. 8 faixas calibradas de <30 a ≥90 (ver tabela abaixo). |
|  | NPS Médio | ATIVO | Faixas Fixas | Maior = Melhor | 10.0 | Satisfação. 6 faixas calibradas para base Recrutei (73% NPS ≥9.5). Ver tabela abaixo. |
|  | Ciclo mediano de vendas | ATIVO | Faixas Fixas | Menor = Melhor | 5 | Velocidade de fechamento. 6 faixas de ≤15 a >90 dias. Peso reduzido (cobertura parcial). |
|  | TABELA DE FAIXAS — % Vagas Ruins |  |  |  |  |  |
|  | Faixa de Percentual | Classificação | Nota | Cor |  |  |
|  | 0 a 10% | Excelente (Top Tier) | 10 |  |  |  |
|  | 10,1 a 20% | Excelente | 9 |  |  |  |
|  | 20,1 a 30% | Ótimo | 8 |  |  |  |
|  | 30,1 a 35% | Bom | 7 |  |  |  |
|  | 35,1 a 40% | Ok / Regular | 6 |  |  |  |
|  | 40,1 a 45% | Preocupante | 5 |  |  |  |
|  | 45,1 a 50% | Alerta (Início do Ruim) | 4 |  |  |  |
|  | 50,1 a 60% | Ruim | 3 |  |  |  |
|  | 60,1 a 70% | Muito Ruim | 2 |  |  |  |
|  | Acima de 70% | Péssimo | 1 |  |  |  |
|  | Nota: Quando o valor de % Vagas Ruins está vazio ou é 0, a nota atribuída é 5 (Preocupante) como score neutro. |  |  |  |  |  |
|  | TABELA DE FAIXAS — % do MRR Total |  |  |  |  |  |
|  | Faixa | Classificação | Nota | Lógica |  |  |
|  | ≥ 15% | Market fit dominante | 10 | Segmento comprovado — concentra receita de forma significativa. |  |  |
|  | 10% a 14,9% | Market fit muito forte | 9 | Alta representatividade na receita. Presença consolidada. |  |  |
|  | 7% a 9,9% | Market fit forte | 8 | Contribuição relevante. Segmento com tração real. |  |  |
|  | 5% a 6,9% | Market fit sólido | 7 | Participação consistente. Potencial de crescimento. |  |  |
|  | 3% a 4,9% | Market fit moderado | 6 | Contribui, mas não domina. Requer análise complementar. |  |  |
|  | 2% a 2,9% | Market fit emergente | 5 | Presença inicial. Pode indicar oportunidade ou nicho. |  |  |
|  | 1% a 1,9% |  |  |  |  |  |
|  | < 1% | Sem market fit | 2 | Receita irrelevante — não comprova fit. |  |  |
|  | Nota: Escala granular com 8 faixas calibradas pela distribuição real dos dados. Diferencia setores no range 1%-10% onde a maioria se concentra. |  |  |  |  |  |
|  | TABELA DE FAIXAS — Nº de Clientes |  |  |  |  |  |
|  | Faixa | Classificação | Nota | Lógica |  |  |
|  | ≥ 10 clientes | Amostra validada | 10 | Dados estatisticamente confiáveis. Teto: mais de 10 não muda a confiança. |  |  |
|  | 7 a 9 clientes | Boa amostra | 8 | Amostra razoável para tirar conclusões. |  |  |
|  | 5 a 6 clientes | Amostra mínima | 6 | Alguns dados, mas conclusões com cautela. |  |  |
|  | 3 a 4 clientes | Amostra fraca | 4 | Poucos clientes — dados podem ser enviesados. |  |  |
|  | 1 a 2 clientes |  |  |  |  |  |
|  | 0 clientes | Sem dados | 0 | Sem clientes = sem informação. |  |  |
|  | Nota: Este indicador mede confiança estatística, não qualidade. O teto em 10 clientes garante que ter 80 clientes não gera vantagem artificial sobre ter 15. |  |  |  |  |  |
|  | TABELA DE FAIXAS — Healthscore Médio |  |  |  |  |  |
|  | Faixa | Classificação | Nota | % da base real |  |  |
|  | ≥ 90 | Excelente | 10 | 22.3% |  |  |
|  | 80 a 89 | Muito Bom | 9 | 15.2% |  |  |
|  | 70 a 79 | Bom | 7 | 12.0% |  |  |
|  | 60 a 69 | Regular (mediana) | 5 | 9.8% |  |  |
|  | 50 a 59 | Atenção | 4 | 7.1% |  |  |
|  | 40 a 49 | Preocupante | 3 | 10.3% |  |  |
|  | 30 a 39 |  |  |  |  |  |
|  | < 30 | Crítico | 1 | 16.8% |  |  |
|  | Nota: Faixas calibradas com dados reais de 184 clientes (47 sem dado = score neutro 5). Mediana=69, média=64. Distribuição bimodal com picos em <30 e ≥90. |  |  |  |  |  |
|  | TABELA DE FAIXAS — NPS Médio |  |  |  |  |  |
|  | Faixa | Classificação | Nota | % da base real |  |  |
|  | ≥ 9.5 | Promotor forte (padrão Recrutei) | 10 | 73.4% |  |  |
|  | 9.0 a 9.4 | Promotor | 9 | 5.7% |  |  |
|  | 8.0 a 8.9 | Promotor leve / Zona de atenção | 7 | 7.9% |  |  |
|  | 7.0 a 7.9 | Passivo | 5 | 6.6% |  |  |
|  | 5.0 a 6.9 |  |  |  |  |  |
|  | < 5.0 | Detrator | 1 | 1.7% |  |  |
|  | Nota: 73% dos clientes Recrutei têm NPS ≥9.5. Faixas calibradas para dar resolução na parte inferior (7-9) onde a variação é significativa. Mediana=10, média=9.3. |  |  |  |  |  |
|  | TABELA DE FAIXAS — Ciclo Mediano de Vendas |  |  |  |  |  |
|  | Faixa (dias) | Classificação | Nota | Lógica |  |  |
|  | ≤ 15 dias | Venda rápida | 10 | Fechamento ágil. Baixo CAC, alta eficiência comercial. |  |  |
|  | 16 a 30 dias | Ciclo saudável | 8 | Onde a maioria da Recrutei vive (mediana ~28 dias). |  |  |
|  | 31 a 45 dias | Ciclo moderado | 6 | Aceitável, mas exige mais esforço comercial. |  |  |
|  | 46 a 60 dias | Ciclo longo | 4 | Custo de aquisição elevado. |  |  |
|  | 61 a 90 dias |  |  |  |  |  |
|  | > 90 dias | Problemático | 1 | Ciclo extremo. Tecnologia (96d) e Professional (56d) se destacam negativamente. |  |  |
|  | Nota: Dados disponíveis apenas para Tipo de Empresa, Setor e Plano. Nas demais tabelas, segmentos sem dado recebem nota neutra 5. Peso reduzido de 10 para 5 por cobertura parcial. |  |  |  |  |  |
|  | TABELA DE FAIXAS — MRR Individual (R$) — REMOVIDA |  |  |  |  |  |
|  | Faixa (R$) | Classificação | Nota | Lógica |  |  |
|  | ≥ R$ 3.000 | Alto valor (top 5%) | 10 | Cliente premium com alta contribuição de receita. |  |  |
|  | R$ 2.000 a R$ 2.999 | Muito bom (top 10%) | 9 | Acima do P90. Cliente estratégico. |  |  |
|  | R$ 1.500 a R$ 1.999 | Bom (top 20%) | 8 | Acima do P75. Receita sólida. |  |  |
|  | R$ 1.000 a R$ 1.499 | Acima da mediana | 7 | Receita acima da mediana (R$ 890). |  |  |
|  | R$ 700 a R$ 999 | Mediano | 6 | Zona da mediana. Receita padrão. |  |  |
|  | R$ 500 a R$ 699 | Abaixo da mediana | 5 | Receita moderada. Abaixo do P50. |  |  |
|  | R$ 300 a R$ 499 |  |  |  |  |  |
|  | < R$ 300 | Muito baixo | 2 | Receita mínima. Bottom 5%. |  |  |
|  | Nota: Tabela removida do modelo em Abr/2026. Apenas a tabela "% do MRR Total" (segmento) tem efeito no score. Faixas mantidas apenas para referência histórica. |  |  |  |  |  |
|  | SCORES HERDADOS — Scoring Individual |  |  |  |  |  |
|  | A variável Ciclo de Vendas é métrica de segmento, não de cliente individual. No Scoring Individual, o score dessa variável é herdado do segmento Setor do cliente via INDEX/MATCH referenciando a tabela 3B (Score por Setor) da aba Scoring ICP. A variável Nº de Clientes foi removida do modelo em Abr/2026. |  |  |  |  |  |
|  | Exemplo: cliente do setor 'Tecnologia / TI' herda o Score Ciclo do segmento 'Tecnologia / TI' na aba Scoring ICP. Se o setor não for encontrado, recebe nota neutra 5. |  |  |  |  |  |
|  | HISTÓRICO DE ALTERAÇÕES |  |  |  |  |  |
|  | Data | Alteração | Detalhes |  |  |  |
|  | Mar/2026 | Criação do modelo | Modelo ICP com 8 variáveis, normalização Min/Max, 7 abas. |  |  |  |
|  | Mar/2026 | Remoção: Candidatos/Vaga | Variável removida do scoring (peso=0). |  |  |  |
|  | Mar/2026 | Novo método: % Vagas Ruins | Min/Max → Faixas Fixas. 10 faixas. Peso: 30→35. |  |  |  |
|  | Mar/2026 | Remoção: ACV Médio | Variável removida do scoring (peso=0). |  |  |  |
|  | Mar/2026 | Novo método: % MRR Total | Min/Max → Faixas com teto (≥10% = nota máxima). |  |  |  |
|  | Mar/2026 | Novo método: Nº Clientes | Min/Max → Faixas com teto (≥10 = nota máxima). |  |  |  |
|  | Mar/2026 | Novo método: Healthscore | Min/Max → Faixas Fixas calibradas (184 clientes). |  |  |  |
|  | Mar/2026 | Novo método: NPS | Direto → Faixas Fixas calibradas (73% base ≥9.5). |  |  |  |
|  | Mar/2026 | Novo método: Ciclo de Vendas | Min/Max → Faixas Fixas (≤15d a >90d). Peso: 10→5. |  |  |  |
|  | Mar/2026 | Modelo 100% faixas fixas | Todas as variáveis ativas usam faixas fixas. Nenhuma com Min/Max. |  |  |  |
|  | Mar/2026 | Normalização: Colaboradores | 17 variantes padronizadas → 9 faixas canônicas. Seção 2B reescrita. |  |  |  |
|  | Mar/2026 | Scoring Individual completo | Adicionadas 3 variáveis faltantes: MRR Individual (faixas), Nº Clientes e Ciclo (herdados do segmento Setor). SCORE TOTAL agora usa todas as 6 variáveis ativas. |  |  |  |
|  | Abr/2026 | Recalibração: % MRR Total | Escala ampliada de 5 para 8 faixas para maior granularidade na faixa 1-10%. |  |  |  |
|  | Abr/2026 | Remoção: Nº de Clientes | Variável removida do scoring (peso=0). Não contribui mais para o SCORE TOTAL. |  |  |  |
|  | Abr/2026 | Remoção: MRR Individual (R$) | Tabela de faixas de MRR Individual removida. Apenas "% do MRR Total" (segmento) permanece ativa no scoring. |  |  |  |
|  | Abr/2026 | Normalização: Colunas auxiliares | Adicionados headers e formatação numérica às colunas K-S do Scoring Segmentos (dados brutos que justificam os scores). |  |  |  |


## Aba: Base 

| col1 | Nome do Cliente | Setor normalizado | Colaboradores linkedin | Estado | Cidade | Tipo de Empresa | Plano | Status | Valor MRR (R$) | NPS Médio | Healthscore | Candidatos/Vaga | % Vagas Ruins | Pesq2026: Cargo | Pesq2026: Tipo Organização | Pesq2026: Segmento | Pesq2026: Nº Colaboradores | Pesq2026: Gestão antes Recrutei | Pesq2026: Motivo escolha | Pesq2026: Impacto eficiência | Pesq2026: Descrição Recrutei | Pesq2026: Problema a resolver | PesqAntiga: Satisfação (1-10) | PesqAntiga: Recomendação (1-10) | PesqAntiga: Funcionalidades usadas | PesqAntiga: Impacto sem Recrutei | PesqAntiga: Como descobriu | PesqAntiga: Por que escolheu | PesqAntiga: Melhoria eficiência | PesqAntiga: Satisfação atração | PesqAntiga: Satisfação triagem | PesqAntiga: Funcionalidades desejadas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 3AM IT Services | Tecnologia / TI | 201-500 | São Paulo | São Paulo | Empresa | Premium | Contrato Vencido | 567.4 | 6.8 | 90 | 55.3 | 0.5091 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | A EXECUTIVA | Serviços | 51-200 | São Paulo | Nova Odessa | Empresa | Premium | expiring60 | 2350 | 8.2 | 100 | 21.7 | 0.7373 | Coordenadora de RH | Consultoria de R&S / RPO |  |  | Sistema interno / ERP com módulo de RH | Buscar uma ferramenta que atendesse a nossa demanda, em várias regiões. | Impacto moderado | Moderado | Alcançar mais candidatos |  |  |  |  |  |  |  |  |  |  |
|  | A&L RH | RH / Recrutamento | 51-200 | São Paulo | São Paulo | Consultoria | Professional | expiring60 | 616 | 4 | 34 | 57.9 | 0.381 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | ADEMAR ANTONIO MARÇAL | Agro / Energia | Sem classificação | Bahia | Riachão das Neves | Empresa | Premium IA | Ativo | 870.3 | 10 | 21 | 86.6 | 0.2857 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | AFIC - i9 Empregos | RH / Recrutamento | Sem classificação | São Paulo | Santo André | Consultoria | Premium IA | Ativo | 750 | 10 | 33 | 79.6 | 0.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | AGRO CAPITAL SA | Agro / Energia | Sem classificação | Alto Paraná | Ciudad del Este | Empresa | Professional | Ativo | 577 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | AMPLA SLI TRANSPORTES | Transporte / Logística | Sem classificação | Minas Gerais | Varginha | Empresa | ULTRA | expiring15 | 1477 | 10 |  |  |  | head de gente e gestão | Empresa (contratação interna) | transporte | 201 a 500 | Sistema interno / ERP com módulo de RH | numero de portais de vagas de emprego atrelados ao Recrutei | Alto impacto | é bom, porém tem apresentado muita instabilidade | Maior atração em vagas operacionais. Hoje minhas vagas são divulgadas pelo Recrutei em portais, porém quando eu patrocino direto nesses mesmos portais, o alcance é maior. Exemplo: Indeed. |  |  |  |  |  |  |  |  |  |  |
|  | AUSTER CONTABILIDADE ESTRATEGICA | Contabilidade | 51-200 | Minas Gerais | Uberlândia | Empresa | Professional | Ativo | 1006.6 | 10 | 93 | 112.1 | 0.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | AX4B | Tecnologia / TI | 201-500 | São Paulo | São Paulo | Empresa | Premium | Contrato Vencido | 406.98 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Acelera RH | RH / Recrutamento | 11-50 | São Paulo | São Paulo | Consultoria | ULTRA | Contrato Vencido | 2914.48 | 7.5 | 97 | 40.4 | 0.5865 | Consultor de RH | Consultoria de R&S / RPO |  |  | Outro ATS (Sistema de recrutamento e seleção) | Praticidade | Impacto moderado | Ótima ferramenta | Ajuda na triagem de currículos | 8.0 \| 7.0 \| 9.0 \| 10.0 | 9.0 \| 6.0 \| 9.0 \| 10.0 | Rê (IA da Recrutei), Base de talentos, Portal de vagas, Perguntas personalizadas, Relatórios Gerais, Motivos de reprovação, Ações em massa na base de talentos, Ações em massa no processo seletivo, Histórico da vaga, Recrutest (avaliação comportamental), Classificação de candidatos (estrelas) \| Rê (IA da Recrutei), Base de talentos, Portal de vagas, Compartilhamento de perfis, Perguntas personalizadas, Templates de mensagens, Motivos de reprovação, Gerenciar equipe, Integrações, Filtros avançados da base de talentos, Filtros no processo seletivo, Ações em massa na base de talentos, Ações em massa no processo seletivo, Histórico da vaga, Histórico do candidato, Automações, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Contratação de candidato, Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Tags de candidatos \| Kanban, Base de talentos, Portal de vagas, Scorecard, Gerenciar equipe, Automações, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos \| Kanban, Rê (IA da Recrutei), Base de talentos, Perguntas personalizadas, Relatórios Gerais, Templates de mensagens, Extensão Linkedin, Automações, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Contratação de candidato, Recrutest (avaliação comportamental), Classificação de candidatos (estrelas) | se adaptar a outra plataforma do zero traz sempre desafios. \| Nem consigo pensar, para nós, muito impacto por sermos clientes aderentes e termos nosso banco de dados na plataforma. \| Acho que o mercado perde uma ferramenta de fácil utilização.  \| Iria dificultar bastante os meus processos de RS. Hoje faço organização, pareceres, contratações, comunicados, feedbacks tudo por ele. | Google | Foco em atuar com consultoria, naquele momento | 71 a 80% \| 51 a 60% \| 51 a 60% \| 91 a 100% | 4.0 \| 2.0 \| 2.0 \| 5.0 | 4.0 \| 3.0 \| 3.0 \| 5.0 | Eu acredito que a IA poderia ser desenvolvida. \| Programação de reprovação (data e hora) para não precisar voltar na plataforma só para fazer isso, eliminação ou avançar de fase de acordo com as respostas das perguntas fazendo com que elas sejam obrigatórias e inclusão de testes na base da plataforma (Teste vídeo,  Excel, matemática, logica e outros).  Na reunião de segunda fiz as colocações com o Murilo e essas sugestões! \| A divulgação de vagas - Acho que recebemos poucas candidaturas orgânicas da própria ferramenta \| No momento não |
|  | Aena Brasil | Construção / Infraestrutura | 5.001-10.000 | São Paulo | São Paulo | Empresa | Premium IA | Ativo | 3120 | 9.2 | 93 | 210.1 | 0.087 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Age Telecom | Tecnologia / TI | 51-200 | Distrito Federal | Brasília | Empresa | Premium IA | Contrato Vencido | 1677.9 | 9.5 | 14 | 50.5 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Agl Consultoria e Treinamentos | Consultoria Empresarial | Sem classificação | Pernambuco | Recife | Consultoria | Professional | Ativo | 278.1 | 10 | 27 | 11.8 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Agro+ Gestão e Negócios | Agro / Energia | 11-50 | Mato Grosso do Sul | Campo Grande | Empresa | Professional | Contrato Vencido | 399 | 6 | 42 | 71.9 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Agência Recrutar | RH / Recrutamento | 51-200 | Rio de Janeiro | Itaperuna | Consultoria | Premium | Contrato Vencido | 750 | 10 | 89 | 56.5 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Albany International | Indústria / Manufatura | 1.001-5.000 | Santa Catarina | Indaial | Empresa | Start | Contrato Vencido | 329 | 7 | 28 | 39.5 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Alpha Estágio | RH / Recrutamento | 51-200 | São Paulo | Ribeirão Preto | Empresa | Premium | Ativo | 1000 | 10 | 100 | 21.8 | 0.7982 |  |  |  |  |  |  |  |  |  | 8 | 8 | Kanban, Portal de vagas, Scorecard, Motivos de reprovação, Gerenciar equipe, Automações, Recrutest (avaliação comportamental), Fluxo de aprovação de vagas | mudaria de ATS | internet | funcionalidades | 21 a 30% | 3 | 3 | mais indicadores para gerenciamento de custos, desempenho por recrutador |
|  | Andreani Logística | Transporte / Logística | 5.001-10.000 | São Paulo | Embu das Artes | Empresa | ULTRA | Ativo | 1500 | 10 |  | 99.9 | 0.125 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Armco do Brasil | Indústria / Manufatura | 501-1.000 | São Paulo | Jacareí | Empresa | ULTRA | Ativo | 1311.7 | 9 | 86 | 57.9 | 0.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Arpo Talent | RH / Recrutamento | 11-50 | Paraná | Curitiba | Consultoria | Premium | Contrato Vencido | 1069.45 | 8.3 |  |  |  | Partner \| socia | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets) \| Outro ATS (Sistema de recrutamento e seleção) | Custo Benefício \| praticidade | Transformou nosso processo \| Impacto moderado | Essencial \| pratico | Não sei dizer \| relatorio |  |  |  |  |  |  |  |  |  |  |
|  | Aspil Aspiração e Serviços Industriais LTDA | Indústria / Manufatura | 201-500 | Bahia | Camaçari | Empresa | ULTRA | Ativo | 1298 | 10 | 22 | 216.8 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Ataway do Brasil Consultoria | Serviços | 201-500 | São Paulo | São Paulo | Empresa | Premium | Contrato Vencido | 890 | 10 | 77 | 21.4 | 0.831 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Avvio | RH / Recrutamento | 51-200 | São Paulo | Vinhedos | Consultoria | Premium IA | Ativo | 1077.08 | 10 | 74 | 54.5 | 0.3832 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Azevedo Sette Advogados | Jurídico | 501-1.000 | Minas Gerais | Belo Horizonte | Empresa | Professional | expiring60 | 607.29 | 10 | 83 | 49.8 | 0.2308 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | BASE Digital | Tecnologia / TI | 51-200 | Rio Grande do Sul | Porto Alegre | Empresa | Premium | Contrato Vencido | 600 | 7 | 53 | 214.3 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | BMC | Tecnologia / TI | Sem classificação | Minas Gerais | Ouro Fino | Consultoria | Premium | Contrato Vencido | 1400 | 10 | 100 | 47.1 | 0.5822 | Socia  \| Sócio executivo da BM VAGAS - Franqueado \| Socia executiva  e Tech Recruiter | Consultoria de R&S / RPO |  |  | E-mail e pastas compartilhadas \| Planilhas (Excel / Google Sheets) \| Planilhas (Excel / Google Sheets) | Preço e plataforma responsiva  \| Organização e apresentação visual \| A compra da Franquia da BM Vagas | Alto impacto \| Transformou nosso processo \| Impacto moderado | ATS de fácil uso, automatizada, com valor agregado por ter teste comportamental e suporte humano de alta qualidade.  \| Plataforma completa e atualizada \| Faz a diferença na organização do dia a dia e facilita os processos. | Observamos que, inicialmente, o volume de candidaturas era alto, porém houve uma redução, e atualmente algumas vagas apresentam baixa aderência de candidatos. \| No kamban - poder excluir candidatura - campo para por candidato inadequado (não contratar)  \| Ter mais alcance |  |  |  |  |  |  |  |  |  |  |
|  | BNG METALMECÂNICA | Construção / Infraestrutura | 51-200 | Espírito Santo | Serra | Empresa | Premium | Ativo | 1558.1 | 5.8 | 24 | 165.9 | 0.0545 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Beagle | Comércio / Varejo | 501-1.000 | Santa Catarina | Blumenau | Empresa | Recrutei Pass | Contrato Vencido | 1500 | 8.2 | 88 | 62 | 0.4302 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Bidweb Security IT | Tecnologia / TI | 51-200 | Pernambuco | Recife | Empresa | Premium | Contrato Vencido | 689 | 10 | 48 | 67.5 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Blips | Serviços Financeiros | 51-200 | Minas Gerais | Uberlândia | Startup | ULTRA | Ativo | 2892.21 | 7.5 | 87 | 142.3 | 0.2143 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Brokers Brasil | Imobiliário | 11-50 | São Paulo | São Paulo | Empresa | Professional | Ativo | 784.49 | 0 |  | 49.7 | 0.4737 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | COMPSIS Computadores e Sistemas Indutria e Com Ltda | Tecnologia / TI | 51-200 | São Paulo | São José dos Campos | Empresa | Professional | Ativo | 483.44 | 10 | 48 | 111.8 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | CONECT RH | RH / Recrutamento | Sem classificação | Paraná | Boa Vista | Consultoria | Premium | Contrato Vencido | 509.15 | 5.5 | 86 | 72.3 | 0.2195 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | CONTROLLER DESENVOLVIMENTO HUMANO E ORGANIZACIONAL | RH / Recrutamento | 51-200 | Rio Grande do Sul | Caxias do Sul | Consultoria | Premium IA | Contrato Vencido | 1197 | 9.3 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | CONVERGÊNCIA TELEINFORMÁTICA LTDA | Tecnologia / TI | 51-200 | São Paulo | São José dos Campos | Empresa | Professional | Ativo | 577 | 10 | 86 | 82.6 | 0.1579 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | CRP TECH S.A | Tecnologia / TI | 201-500 | Tocantins | Palmas | Empresa | Professional | Ativo | 850 | 9.8 | 98 | 141.8 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Casagrande recrutamento | RH / Recrutamento | 51-200 | Santa Catarina | Araranguá | Consultoria | Premium | Contrato Vencido | 539 | 10 | 30 | 14.6 | 0.8571 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Cascadura Group | Indústria / Manufatura | 201-500 | Bahia | Salvador | Empresa | Professional | Ativo | 992.97 | 10 | 73 | 128 | 0.2692 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Cloudster | Tecnologia / TI | 11-50 | Paraná | Curitiba | Empresa | ULTRA | Ativo | 1298 | 10 | 49 | 104.5 | 0.5385 | Analista de Recrutamento e Seleção | Empresa (contratação interna) | Tecnologia | Até 50 | Planilhas (Excel / Google Sheets), LinkedIn Recruiter | Centralização das informações, organização e automações. | Transformou nosso processo | A Recrutei me ajuda a otimizar meu processo seletivo. | Integração com o whatsapp para envio de mensagem em massa. Melhorar a entrevista por IA, transformar ela em algo mais fluido com poucas perguntas e mais objetivas. |  |  |  |  |  |  |  |  |  |  |
|  | Configr | Tecnologia / TI | 11-50 | Distrito Federal | Brasília | Empresa | Professional | Contrato Vencido | 350.36 | 10 | 12 | 658 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Consigaz | Agro / Energia | 1.001-5.000 | São Paulo | Barueri | Empresa | ULTRA | Ativo | 2801.5 | 8.9 | 100 | 149.1 | 0.4011 | RH \| Analista de Recursos Humanos | Empresa (contratação interna) | GLP \| Distribuição de Gás | 501 a 1000 \| +1000 | Planilhas (Excel / Google Sheets), LinkedIn Recruiter \| Outro ATS (Sistema de recrutamento e seleção) | Facilidade nos acessos e controle \| Agilidade | Transformou nosso processo \| Alto impacto | Excelência  \| Agilidade e qualidade | No momento me atende bem \| Variedades de candidatos pré aprovados | 7 | 7 | Rê (IA da Recrutei), Portal de vagas, Ações em massa no processo seletivo, Fluxo de aprovação de vagas | boa plataforma, preço justo por isso teria impacto |  |  | 51 a 60% | 4 | 4 | Historico com e-mail enviado ao candidato' |
|  | Contalents | RH / Recrutamento | 51-200 | São Paulo | São Paulo | Consultoria | Premium IA | expiring60 | 986.4 | 10 | 56 | 51.3 | 0.4902 | Socio | Consultoria de R&S / RPO |  |  | Outro ATS (Sistema de recrutamento e seleção) | Testes disc, apis. | Alto impacto | Um ats de qualidade, que te da liberdade de realizar testes, integrações customizadas mas uma base de candidatos ainda em expansão. | Maior base de candidatos, ainda dependemos de outras plataformas pra algumas posições. |  |  |  |  |  |  |  |  |  |  |
|  | DELLA E DELLE COSMETICOS | Serviços | 51-200 | Espírito Santo | Serra | Empresa | Premium | Contrato Vencido | 399.05 | 10 | 14 | 18 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | DIPECARR | Indústria / Manufatura | 201-500 | São Paulo | Presidente Prudente | Empresa | Premium IA | Contrato Vencido | 1689.1 | 10 | 81 | 99 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | DIVISA VEICULOS LTDA | Indústria / Manufatura | 201-500 | Paraná | Foz do Iguaçu | Empresa | Professional | Contrato Vencido | 459 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | DM Gestão de Pessoas | RH / Recrutamento | Sem classificação | Pernambuco | Caruaru | Consultoria | Start | Contrato Vencido | 219 | 9 | 43 | 21 | 0.7143 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Despachante Marcelino | Indústria / Manufatura | 51-200 | Santa Catarina | Florianópolis | Empresa | Professional | Ativo | 776.6 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Digisystem | Tecnologia / TI | 1.001-5.000 | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 6498.1 | 8.7 | 100 | 137.1 | 0.207 | Gerente de Infraestrutura de TI \| Gerente de suporte técnico em TI \| Coordenador suporte tecnico | Empresa (contratação interna) | Tecnologia  \| Tecnologia da Informação \| TI | +1000 | Outro ATS (Sistema de recrutamento e seleção) \| Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, LinkedIn Recruiter \| Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, Sistema interno / ERP com módulo de RH | feedbacks de melhor plataforma \| Organização \| Facilidade e unificação do processo seletivo | Alto impacto \| Transformou nosso processo \| Alto impacto | Excelência  \| Sistema perfeito \| Top | na parte de RH a Recrutei resolve todos.  \| Até então, nada! \| Neste momento atende bem. |  |  |  |  |  |  |  |  |  |  |
|  | Dominik Comercio e Industria de Metais e Equipamentos Ltda | Indústria / Manufatura | 51-200 | Santa Catarina | São José | Empresa | ULTRA | Ativo | 1397.9 | 10 | 67 | 142.6 | 0.2222 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Duo Consultoria | RH / Recrutamento | 51-200 | Minas Gerais | Belo Horizonte | Consultoria | Premium | Ativo | 618.05 | 7.8 | 13 | 23.4 | 0.6296 |  |  |  |  |  |  |  |  |  | 9 | 9 | Base de talentos, Portal de vagas, Relatórios Gerais, Ações em massa no processo seletivo, Histórico do candidato, Mensagens via Whatsapp para candidatos, Fluxo de aprovação de vagas | tornaria nossos processos bem confusos de demorados | Indicação de uma funcionária | Por vivência positiva de uma funcionária | 61 a 70% | 4 | 4 | No momento, o que o sistema nos fornece, atende bem. |
|  | EDSON TERRA HUNTING & MENTORING | RH / Recrutamento | 51-200 | Rio Grande do Sul | Osório | Consultoria | Premium IA | Ativo | 967 | 10 | 69 | 26.9 | 0.6875 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | EFEITO BORBOLETA DESENVOLVIMENTO HUMANO LTDA | RH / Recrutamento | 51-200 | São Paulo | Capivari | Consultoria | Professional | Contrato Vencido | 577 | 10 | 49 | 10 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | ELEVARE JURIDICO | Jurídico | 11-50 | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 1669.5 | 10 |  | 67.8 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | ELO ASSESSORIA | RH / Recrutamento | 51-200 | Rio Grande do Norte | Natal | Consultoria | Professional | Ativo | 636.2 | 10 | 13 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Ecovale RH | RH / Recrutamento | 51-200 | Minas Gerais | Ipatinga | Consultoria | Premium IA | Contrato Vencido | 967 | 10 | 85 | 31.7 | 0.66 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Emiteaí Soluções em Tecnologia | Transporte / Logística | 51-200 | Santa Catarina | Blumenau | Startup | Premium IA | Ativo | 1345.9 | 8.6 | 75 | 142.1 | 0.0625 | Analista de RH | Empresa (contratação interna) | LogTech | 51 a 200 | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | ATS para centralizar todas as informações, sair de planilhas. | Transformou nosso processo | Que é um ótimo ATS, custo-benefício bom e funcionalidades medianas entre as opções de mercado. | Dashboard de dados mais específicas, ex: SLA por etapa. |  |  |  |  |  |  |  |  |  |  |
|  | Engaja Soluções Corporativas | RH / Recrutamento | 11-50 | São Paulo | São João da Boa Vista | Consultoria | Professional | Ativo | 900 | 9 | 62 | 110.4 | 0.28 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Equipe Certa | RH / Recrutamento | 51-200 | Rio de Janeiro | Rio de Janeiro | Consultoria | Premium | Contrato Vencido | 1450 | 10 | 90 | 118.3 | 0.3768 |  |  |  |  |  |  |  |  |  | 8.0 \| 7.0 \| 8.0 \| 10.0 \| 8.0 | 8.0 \| 10.0 \| 7.0 \| 7.0 \| 10.0 \| 8.0 | Kanban, Base de talentos, Portal de vagas, Área de clientes, Perguntas personalizadas, Scorecard, Relatórios Gerais, Templates de mensagens, Motivos de reprovação, Perfis de acesso, Gerenciar equipe, Integrações, Extensão Linkedin, Filtros avançados da base de talentos, Filtros no processo seletivo, Ações em massa na base de talentos, Ações em massa no processo seletivo, Histórico da vaga, Histórico do candidato, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Contratação de candidato, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Tags de candidatos, Fluxo de aprovação de vagas \| Kanban, Portal de vagas, Compartilhamento de perfis, Área de clientes, Perguntas personalizadas, Scorecard, Relatórios Gerais, Motivos de reprovação, Perfis de acesso, Gerenciar equipe, QR code do portal de vagas, Filtros avançados da base de talentos, Filtros no processo seletivo, Histórico da vaga, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Fluxo de aprovação de vagas \| Base de talentos, Portal de vagas, Compartilhamento de perfis, Área de clientes, Perguntas personalizadas, Scorecard, Relatórios Gerais, Templates de mensagens, Motivos de reprovação, Perfis de acesso, Widget de vagas, QR code do portal de vagas, Filtros avançados da base de talentos, Filtros no processo seletivo, Ações em massa no processo seletivo, Solicitação de informações para candidatos, Contratação de candidato, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos, Classificação de candidatos (estrelas) \| Base de talentos, Portal de vagas, Scorecard, Motivos de reprovação, Ações em massa no processo seletivo, Recrutest (avaliação comportamental) \| Base de talentos, Portal de vagas, Compartilhamento de perfis, Scorecard, Templates de mensagens, Ações em massa no processo seletivo, Histórico da vaga, Histórico do candidato, Mensagens via Whatsapp para candidatos, Contratação de candidato \| Kanban, Base de talentos, Portal de vagas, Compartilhamento de perfis, Área de clientes, Perguntas personalizadas, Scorecard, Relatórios Gerais, Motivos de reprovação, Filtros avançados da base de talentos, Filtros no processo seletivo, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos | Talvez uma boa plataforma com bom custo benefício faça falta. \| Muito ruim! \| Seria bem ruim para a maioria da consultorias. \| Muito grande. Faz parte da minha rotina diária. \| Dificuldade em achar outra plataforma com bom custo benefício  \| Não conseguiria separar os processos de cada cliente, além de perder toda a base de talentos já cadastrada. | Pesquisas no google. \| Google | Bom custo benefício e boa facilidade na utilização. Apresenta maiores funcionalidades. \| Por ser voltada também para consultorias | 81 a 90% \| 61 a 70% \| 71 a 80% \| 21 a 30% \| 71 a 80% \| 91 a 100% | 5.0 \| 2.0 \| 3.0 \| 4.0 \| 5.0 \| 5.0 | 4.0 \| 2.0 \| 5.0 \| 2.0 | Poderiam melhorar a parte de levantamento de dados de diversidade, pois os relatórios de dashboards não batem com os dados reais. \| Que os perfis dos candidatos ficassem com todas as informações visíveis, incluindo as observações.  Melhorar os relatórios de diversidade Os termos de avaliação do score card são muito arcaicos: Deveriam ser algo como "acima do esperado/dentro do esperado/abaixo do esperado/não detectado" O API permitir a integração com chatbots de terceiros  \| A integração com o whatsapp que foi mencionada, nunca vi. \| Melhorar a possibilidade de filtrar os candidatos que se candidataram para minha vaga de acordo com o que mais necessito. \| Não  \| Sim, poderia ser obrigatório preencher as perguntas de triagem |
|  | Estaleiro Navship | Indústria / Manufatura | 1.001-5.000 | Santa Catarina | Navegantes | Empresa | ULTRA | Contrato Vencido | 3279.8 | 5 | 91 | 65.1 | 0.2222 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Evocont | Consultoria Empresarial | 11-50 | Paraná | Cascavel | Consultoria | Premium | Contrato Vencido | 1000 | 10 | 32 | 10.4 | 0.9167 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Evoluir Recruiter | RH / Recrutamento | 11-50 | Minas Gerais | Contagem | Consultoria | Premium | Contrato Vencido | 504 | 8.8 | 73 | 40.8 | 0.55 | Consultora | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, Outro ATS (Sistema de recrutamento e seleção), Consultoria / agência de recrutamento | Atuação como consultora | Alto impacto | Seu processo de R&S vai se transformar com a Recrutei! | Busca por candidatos por região, estado, cidade, filtros direcionados para facilidade. |  |  |  |  |  |  |  |  |  |  |
|  | Exito Recrutamentos e Seleção | RH / Recrutamento | Sem classificação | Minas Gerais | Uberlândia | Consultoria | ULTRA | Ativo | 1477 | 7 | 21 | 9 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | FADEL TRANSPORTES | Transporte / Logística | 5.001-10.000 | São Paulo | Tatuí | Empresa | ULTRA | Contrato Vencido | 5137.7 | 8.6 | 14 | 1.3 | 1 | ASSISTENTE DE RH | Empresa (contratação interna) | LOGISTICA | 201 a 500 | Planilhas (Excel / Google Sheets) | A VISIBILIDADE | Transformou nosso processo | AMPLA VISIBILIDADE | PESSOAS COM O PERFIL MAIS ADEQUADO |  |  |  |  |  |  |  |  |  |  |
|  | FUNDIÇÃO ARAGUAIA | Indústria / Manufatura | 201-500 | Minas Gerais | Cláudio | Empresa | Professional | Contrato Vencido | 399 | 10 | 14 | 28 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Farma Fácil | Saúde | Sem classificação | Pernambuco | Camocim de São Félix | Empresa | Professional | Ativo | 854.1 | 10 |  | 148.6 | 0 | Gerente de RH | Empresa (contratação interna) | Farmácia Varejo | 201 a 500 | Planilhas (Excel / Google Sheets), Não tínhamos processo estruturado | Produtividade e ganho de tempo nos processos de Seleção/Recrutamento | Alto impacto | Plataforma interessante | Obrigar os candidatos a preencher as informações pessoais como CPF, data de nascimento, cidade que reside por exemplo e destacar que a vaga é em outro estado do que ele reside.  Estou recebendo muitos candidatos de outros estados. |  |  |  |  |  |  |  |  |  |  |
|  | Fluxxus Recursos Humanos | RH / Recrutamento | 51-200 | Rondônia | Porto Velho | Consultoria | Professional | Contrato Vencido | 399 | 9.8 | 9 | 123.6 | 0.1515 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Focus Tributos | Contabilidade | 51-200 | São Paulo | Barueri | Empresa | Premium IA | Contrato Vencido | 1819.8 | 10 |  | 489.7 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | FourHands Brasil | RH / Recrutamento | Sem classificação | Espírito Santo | Serra | Consultoria | Premium | Contrato Vencido | 399 | 10 | 70 | 43.3 | 0.2857 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Fremix | Construção / Infraestrutura | 201-500 | São Paulo | Barueri | Empresa | Premium IA | Ativo | 1061.5 | 10 | 69 | 150.6 | 0.2051 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Fundação Hospital Regional do Câncer | Saúde | 201-500 | São Paulo | Presidente Prudente | Empresa | Premium IA | Ativo | 1236.7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Fênix Consultoria | Contabilidade | Sem classificação | Pernambuco | Olinda | Empresa | Premium IA | Ativo | 967 | 10 | 9 | 43.2 | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | GLA COMÉRCIO DE PRODUTOS VETERINÁRIOS | Agro / Energia | 11-50 | Rio de Janeiro | Rio de Janeiro | Empresa | Professional | Ativo | 616.9 | 9 |  | 60.2 | 0.4444 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | GRUPO C. DINIZ | Comércio / Varejo | 51-200 | Pernambuco | Santa Cruz do Capibaribe | Empresa | Premium IA | Ativo | 1395.8 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Gestão e Propósito | RH / Recrutamento | 51-200 | São Paulo | São Paulo | Consultoria | ULTRA | Contrato Vencido | 1305.57 | 9.8 | 92 | 115 | 0.175 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Global Service Engenharia LTDA | Indústria / Manufatura | 51-200 | São Paulo | São Paulo | Empresa | Premium IA | Contrato Vencido | 967 | 10 | 61 | 152.1 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Decio | Indústria / Manufatura | 1.001-5.000 | Minas Gerais | Uberlândia | Empresa | Recrutei Pass | Contrato Vencido | 2207 | 8.1 | 98 | 51.5 | 0.6135 | Coordenador de Compras \| Supervisora administrativo | Empresa (contratação interna) | Combustíveis \| Restaurante | +1000 \| 51 a 200 | Sistema interno / ERP com módulo de RH | sistematização \| A plataforma facilita a vida dos recrutadores e traz mais inteligência para o processo seletivo, o que considero essencial hoje. | Impacto moderado \| Transformou nosso processo | eficiente \| Uma solução inteligente que simplifica e otimiza todo o processo de recrutamento e seleção. | velocidade na gestão de Currículos \| Mesmo no início da minha jornada em recrutamento, vejo que filtrar candidatos de forma eficiente pode ser desafiador. Acho que a Recrutei poderia evoluir ainda mais em trazer recomendações inteligentes que ajudem a priorizar os melhores perfis de forma rápida. |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Farmaconde | Saúde | 5.001-10.000 | São Paulo | São José dos Campos | Empresa | Premium IA | Ativo | 6282.27 | 4.3 | 100 | 177.5 | 0.3028 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Luta Pela Vida | Saúde | 201-500 | Minas Gerais | Uberlândia | ONG | ULTRA | expiring60 | 934.56 | 10 | 92 | 348.4 | 0.3333 | Recrutamento e Seleção | Empresa (contratação interna) | ONG | 51 a 200 | Outro ATS (Sistema de recrutamento e seleção) | Ter uma plataforma unificada para recrutamento e seleção | Impacto moderado | Ajuda nos processos | N/A |  |  |  |  |  |  |  |  |  |  |
|  | Grupo OK | Serviços | 51-200 | Santa Catarina | São José | Empresa | Premium IA | Contrato Vencido | 986.4 | 1 | 70 | 59 | 0.4722 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Ourho | RH / Recrutamento | 1.001-5.000 | São Paulo | São José dos Campos | Consultoria | ULTRA | Ativo | 7000 | 5.4 | 100 | 58.4 | 0.5101 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Pet Nobre | Comércio / Varejo | 11-50 | Espírito Santo | Vila Velha | Empresa | Premium IA | Ativo | 577 | 10 | 25 | 6.8 | 0.9091 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Trio Eventos e Gastronomia | Eventos | 51-200 | São Paulo | São Paulo | Empresa | ULTRA | expiring30 | 1231.3 | 10 | 62 | 70.8 | 0.3529 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | HSBS | Tecnologia / TI | 51-200 | Pernambuco | Recife | Empresa | Premium IA | Ativo | 1036.9 | 9 | 17 | 73.7 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Hazan Gestão de RH | RH / Recrutamento | 51-200 | Santa Catarina | Florianópolis | Consultoria | Professional | Contrato Vencido | 579 | 7 | 80 | 370 | 0.4091 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Hospital Samar | Saúde | 501-1.000 | Rondônia | Porto Velho | Empresa | Professional | Ativo | 780.25 | 10 | 42 | 128.1 | 0.3158 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Hospital de Amor | Saúde | 1.001-5.000 | São Paulo | Barretos | Empresa | Recrutei Pass | Contrato Vencido | 2890 | 9.6 | 100 | 53.3 | 0.5985 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Humaniza RH | RH / Recrutamento | 51-200 | Pernambuco | Olinda | Consultoria | Premium IA | Ativo | 620.9 | 10 | 84 | 102.2 | 0.1818 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | IBR Engenharia | Construção / Infraestrutura | 51-200 | Santa Catarina | Florianópolis | Empresa | ULTRA | Ativo | 1199.5 | 8 | 17 | 139.5 | 0.1429 | Analista de RH | Empresa (contratação interna) | Engenharia Civil | 51 a 200 | Outro ATS (Sistema de recrutamento e seleção) | Quando procurei a recrutei já atuava com outro Sistema de Recrutamento e Seleção, mas não estava conseguindo receber candidatos aderentes. Como a vida de um RH é muita demanda realmente não podia continuar. Já estou usando a Recrutei a 1 ano e estou muito satisfeita, consigo dar agilidade aos processos e recebo muitos candidatos. As vezes fica até frustrada por não conseguir analisar todos. Estou bastante satisfeita, deixo um obrigada para minha gerente de contas maravilhosa que me acompanha Amanda, obrigada pelo seu trabalho. | Alto impacto | Pra mim, posso descrever em palavras, agilidade, tranquilidade e segurança. | Não, tenho problemas hoje ele não é mais um problema. |  |  |  |  |  |  |  |  |  |  |
|  | INOVAR RH | RH / Recrutamento | 51-200 | Amazonas | Manaus | Consultoria | Premium IA | Contrato Vencido | 1653.75 | 8.9 | 16 | 10.3 | 1 | Recrutadora | Consultoria de R&S / RPO |  |  | Consultoria / agência de recrutamento | Facilidade de conduzir processos e entregar resultados. | Transformou nosso processo | Divisor de águas quando se trata de R&S. | Que eu pudesse adicionar filtros manualmente para vagas específicas na busca de candidatos. |  |  |  |  |  |  |  |  |  |  |
|  | Incorpore RH | RH / Recrutamento | 51-200 | Minas Gerais | Ipatinga | Consultoria | Professional | Contrato Vencido | 802 | 9 | 88 | 172.3 | 0.1795 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Inov9 Consultoria Empresarial | RH / Recrutamento | 51-200 | Minas Gerais | Ipatinga | Consultoria | Premium | Contrato Vencido | 490.97 | 10 | 79 | 26.3 | 0.6818 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Instituto Alpha Lumen | Educação | 51-200 | São Paulo | São José dos Campos | ONG | Professional | Contrato Vencido | 299 | 10 | 17 | 11 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Instituto CNA | Educação | 11-50 | Distrito Federal | Brasília | Empresa | Professional | Contrato Vencido | 319.2 | 0 | 17 | 177.6 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Instituto Cabral | Consultoria Empresarial | 51-200 | Espírito Santo | Vitória | Consultoria | Premium | Contrato Vencido | 1000.02 | 10 | 26 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Instituto Mentoris | RH / Recrutamento | 51-200 | Minas Gerais | Araxá | Consultoria | Premium IA | Contrato Vencido | 816.76 | 9.5 | 42 | 55 | 0.3333 |  |  |  |  |  |  |  |  |  | 9 | 9.0 \| 10.0 | Kanban, Base de talentos, Portal de vagas, Video Entrevista, Compartilhamento de perfis, Perguntas personalizadas, Scorecard, Relatórios Gerais, Motivos de reprovação, Gerenciar equipe, Histórico da vaga, Histórico do candidato, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Contratação de candidato, Recrutest (avaliação comportamental) \| Kanban, Base de talentos, Portal de vagas, Compartilhamento de perfis, Perguntas personalizadas, Scorecard, Relatórios Gerais, Motivos de reprovação, Extensão Linkedin, Filtros avançados da base de talentos, Filtros no processo seletivo, Histórico da vaga, Histórico do candidato, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Contratação de candidato, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos, Classificação de candidatos (estrelas) | Muito ruim na minha area de recrutamento e seleção \| Pergunta dramática. Mas migrar pra outra plataforma traria transtornos, atraso em processos e isso impactaria receita, certamente. | Fui abordada na época pelo Davi Valukas | funcionalidades de operação e gestão e pelo custo benefício | 71 a 80% | 4.0 \| 5.0 | 4 | no momento nenhuma  \| Inserir formulários de testes e documentos iniciais para serem assinados como termo de conflito de interesse e campo para inclusão de documentos pelo candidato. |
|  | IntegraRH | RH / Recrutamento | 51-200 | São Paulo | Ribeirão Preto | Consultoria | Premium IA | Contrato Vencido | 967 | 10 | 91 | 39 | 0.54 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Interface Recursos Humanos Ltda | RH / Recrutamento | 51-200 | Amazonas | Manaus | Consultoria | Premium | Contrato Vencido | 419.3 | 10 | 14 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Inventcloud | Tecnologia / TI | 51-200 | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 1656.21 | 8.5 | 97 | 124.3 | 0.3214 | Analista de Recrutamento e Seleçao | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, Outro ATS (Sistema de recrutamento e seleção), Não tínhamos processo estruturado | Concentrar a informação de Recrutamento e Seleção em um único lugar e trazer visibilidade do andamento das vagas | Alto impacto | Excelente plataforma para atração de candidatos e organização do processo das vagas. | Trazer números reais do processo seletivo, em tempo real de acordo com a respectiva data do mês |  |  |  |  |  |  |  |  |  |  |
|  | Itacorda Industria e Comercio de  Cordas Ltda | Indústria / Manufatura | 201-500 | Santa Catarina | Penha | Empresa | ULTRA | Contrato Vencido | 649 | 9 | 88 | 198.3 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | JAEPEL PAPEIS E EMBALAGENS | Indústria / Manufatura | 501-1.000 | Goiás | Senador Canedo | Empresa | Premium | Contrato Vencido | 599 | 10 | 57 | 77 | 0.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | JOTANUNES CONSTRUTORA LTDA | Construção / Infraestrutura | 1.001-5.000 | Sergipe | Aracaju | Empresa | Professional | Contrato Vencido | 399 | 10 | 36 | 98.1 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | JRH Consultoria Estrategica | RH / Recrutamento | 51-200 | Santa Catarina | Blumenau | Consultoria | Start | Ativo | 229 | 10 | 40 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Jannine Calixto Consultoria em RH | RH / Recrutamento | 1-10 | Pernambuco | Jaboatão dos Guararapes | Consultoria | Professional | Ativo | 643.6 | 10 | 45 | 53 | 0.6667 |  |  |  |  |  |  |  |  |  | 10 | 10 | Base de talentos, Portal de vagas, Recrutest (avaliação comportamental) | Levaria mais tempo na realização do meu trabalho. | Instagram | Valor do investimento e qualidade na entrega | 81 a 90% | 5 | 5 | vídeo currículo |
|  | Jessica Barbiere | RH / Recrutamento | Sem classificação | São Paulo | Sorocaba | Consultoria | Premium IA | Ativo | 1076.85 | 10 | 45 | 25.4 | 0.7727 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | JumperFour Tecnologia | Tecnologia / TI | 11-50 | São Paulo | São Paulo | Empresa | Premium IA | Ativo | 1146 | 10 |  | 54.1 | 0.4167 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | K2 Solutions | Tecnologia / TI | 11-50 | São Paulo | São Paulo | Consultoria | Premium | Contrato Vencido | 478.8 | 9.4 | 14 | 50.8 | 0.4583 | Líder Técnica | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets) | Conheci a empresa que eu trabalho | Impacto moderado | Facilita muito e organiza o processo. Dá para criar histórico de todas as vagas. | Ser homologada com o Linkedin, esse é o único ponto |  |  |  |  |  |  |  |  |  |  |
|  | K2R DH | RH / Recrutamento | 1-10 | Sergipe | Aracaju | Consultoria | Premium IA | Ativo | 979 | 10 |  | 37.8 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Kaz Formaturas | Eventos | 51-200 | São Paulo | São Paulo | Empresa | Premium | Contrato Vencido | 600 | 10 | 46 | 86.1 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Keylead Solutions | RH / Recrutamento | 51-200 | Santa Catarina | Florianópolis | Consultoria | Premium IA | Ativo | 854.1 | 10 |  | 14.7 | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | LABVANTAGE LATAM LTDA | Tecnologia / TI | 51-200 | São Paulo | Barueri | Empresa | Professional | expiring15 | 577 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | LIDER MASTER RH CONSULTORIA | RH / Recrutamento | Sem classificação | Minas Gerais | Uberlândia | Consultoria | Professional | Contrato Vencido | 299.01 | 5.8 | 58 | 109.6 | 0.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | LOTERJ | Hotelaria / Alimentação / Lazer | 51-200 | Rio de Janeiro | Rio de Janeiro | Governo | Premium | Contrato Vencido | 670.1 | 10 | 16 | 143 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Lallemand | Saúde | 201-500 | Minas Gerais | Patos de Minas | Empresa | Premium | Contrato Vencido | 488.9 | 8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Le Batata | Hotelaria / Alimentação / Lazer | 11-50 | Paraná | São José dos Pinhais | Empresa | ULTRA | Contrato Vencido | 1268.1 | 9.6 | 89 | 21.5 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Lello | Imobiliário | 501-1.000 | São Paulo | São Paulo | Empresa | ULTRA | expiring60 | 3496.17 | 10 | 100 | 162 | 0.4202 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Linko BR | Tecnologia / TI | 201-500 | Rio de Janeiro | Rio das Ostras | Empresa | Recrutei Pass | Contrato Vencido | 1912.75 | 8 | 73 | 105.9 | 0.2759 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Lojas Encopel | Comércio / Varejo | Sem classificação | Paraná | Foz do Iguaçu | Empresa | Premium IA | Ativo | 695.7 | 10 |  | 48.2 | 0.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Lucho Lacerda Consultoria | RH / Recrutamento | 51-200 | Rio Grande do Sul | Porto Alegre | Consultoria | Premium IA | Ativo | 1106.8 | 9.8 | 22 | 167.3 | 0.3333 | Recrutador | Empresa (contratação interna) | Gestão Empresarial | Até 50 | Não tínhamos processo estruturado | Velocidade e confiabilidade | Transformou nosso processo | Excelente suporte | Há candidato não inscrito no WhatsApp. O e-mail é mais raro de enviarem respostas. O ideal seria levá-lo a participar |  |  |  |  |  |  |  |  |  |  |
|  | MG contabil | Contabilidade | 51-200 | São Paulo | São Paulo | Empresa | Premium IA | Contrato Vencido | 1389.8 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | MM Consultoria RH | RH / Recrutamento | 51-200 | São Paulo | Piracicaba | Consultoria | Premium IA | Contrato Vencido | 809 | 8.3 | 100 | 39.9 | 0.5926 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | MRV | Construção / Infraestrutura | +10.000 | Minas Gerais | Belo Horizonte | Empresa | ULTRA | Contrato Vencido | 3000 | 9.8 | 96 | 63.2 | 0.4848 | Analista de atração | Empresa (contratação interna) | Construção civil | +1000 | Consultoria / agência de recrutamento | Facilidade de seleção e automatização | Alto impacto | Processos menos manuais e mais assertivos | Pré entrevista via vídeo |  |  |  |  |  |  |  |  |  |  |
|  | MSS Transportes | Transporte / Logística | 201-500 | Paraná | Curitiba | Empresa | Premium IA | Contrato Vencido | 967 | 10 | 69 | 68 | 0.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | MULTFACIL COMERCIAL | Educação | 11-50 | São Paulo | São José dos Campos | ONG | Professional | Ativo | 678 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Maxxi | Tecnologia / TI | 51-200 | São Paulo | Barueri | Empresa | ULTRA | Contrato Vencido | 908.6 | 7.5 | 80 | 187 | 0.08 | Analista de RH | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), Outro ATS (Sistema de recrutamento e seleção) | Otimização do trabalho entregue pela ATS | Alto impacto | Se você busca por uma ferramenta completa, a Recrutei pode ser uma opção. | Acompanhamento do status do processo pelo candidato. |  |  |  |  |  |  |  |  |  |  |
|  | Meireles People & Education | RH / Recrutamento | 51-200 | Minas Gerais | Montes Claros | Consultoria | Professional | Contrato Vencido | 399 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Meso Carreira e Gestão LTDA | RH / Recrutamento | 51-200 | São Paulo | Piracicaba | Consultoria | Recrutei Pass | Contrato Vencido | 1150 | 9.6 | 100 | 76.4 | 0.3205 |  |  |  |  |  |  |  |  |  | 7 | 9 | Portal de vagas, Video Entrevista, Compartilhamento de perfis, Motivos de reprovação, Histórico da vaga, Histórico do candidato, Mensagens via Whatsapp para candidatos, Contratação de candidato, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Fluxo de aprovação de vagas | Acredito que teria que procurar outra ferramenta, seria um transtorno se isso acontecesse repentinamente, mas já tive contato com empresas que usam boas ferramentas também. Para mim o maior impacto seria perder nosso banco de dados. |  |  | 81 a 90% | 3 | 3 | Gostaria que fosse obrigatório o candidato preencher a primeira parte com a idade, cidade e celular. Também que fosse adicionada à minha agenda do Google o agendamento de vídeo entrevista com o candidato, hj tenho que fazer isso manualmente e posso esquecer. |
|  | Mouragro | Agro / Energia | 201-500 | Minas Gerais | Leopoldina | Empresa | Premium IA | Contrato Vencido | 446.5 | 10 | 98 | 78.5 | 0.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | NACIONAL TELHA INDUSTRIA E COMERCIO LTDA | Construção / Infraestrutura | Sem classificação | São Paulo | Sumaré | Empresa | ULTRA | Contrato Vencido | 1166.66 | 10 | 69 | 21.6 | 0.7778 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | NUTRIAMA | Hotelaria / Alimentação / Lazer | 201-500 | Amapá | Macapá | Empresa | Professional | Ativo | 577 | 9.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | NUTRIPURA NUTRIÇÃO ANIMAL | Agro / Energia | 51-200 | Mato Grosso | Rondonópolis | Empresa | Premium IA | Ativo | 1220 | 7 | 45 | 113 | 0.1905 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Naturafrig Alimentos | Hotelaria / Alimentação / Lazer | 5.001-10.000 | São Paulo | Pirapozinho | Empresa | Professional | Ativo | 1198 | 5.5 | 54 | 68.6 | 0.1429 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | NuConecta RH Gestão Empresarial LTDA | RH / Recrutamento | 1-10 | Minas Gerais | Belo Horizonte | Consultoria | Premium IA | Ativo | 1445.7 | 10 |  | 35.8 | 0.6923 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | OBJETIVA MARKETING PROMOCIONAL E EVENTOS LTDA | Serviços | 51-200 | Rio de Janeiro | Rio de Janeiro | Empresa | Premium | Contrato Vencido | 610.04 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | ORTEP SEG ORGANIZACAO TECNICA DE PRECISAO EM SEGURANCA LTDA | Tecnologia / TI | 51-200 | Minas Gerais | Belo Horizonte | Startup | Professional | Contrato Vencido | 519 | 10 | 62 | 47 | 0.45 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | PERSAN Gestão de Pessoas | RH / Recrutamento | 1-10 | Minas Gerais | Patos de Minas | Consultoria | Premium IA | Ativo | 1500 | 10 |  | 3 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | PLAYER CONSULTORIA | RH / Recrutamento | 1-10 | Rio Grande do Sul | Canoas | Consultoria | Premium IA | expiring30 | 1796 | 9.7 | 54 | 43.6 | 0.5 |  |  |  |  |  |  |  |  |  | 9 | 9 | Rê (IA da Recrutei), Portal de vagas, Área de clientes, Templates de mensagens, Motivos de reprovação, Mensagens via Whatsapp para candidatos, Contratação de candidato, Recrutest (avaliação comportamental) \| Base de talentos, Portal de vagas, Calendário, Video Entrevista, Scorecard, Relatórios Gerais, Motivos de reprovação, Filtros avançados da base de talentos, Filtros no processo seletivo, Histórico da vaga, Histórico do candidato, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Comentários nos perfis de candidatos | Perderia a base e todo historico que ja tenho  \| Teríamos que encontrar outra plataforma | Indicaçao | No mmento foi a que me supriu a minhas necessidades | 71 a 80% \| 51 a 60% | 5.0 \| 4.0 | 5.0 \| 4.0 | Relatorios  \| Talvez as impressões das telas |
|  | PROSUL | Construção / Infraestrutura | 501-1.000 | Santa Catarina | Florianópolis | Empresa | ULTRA | Contrato Vencido | 1477 | 10 | 75 | 60 | 0.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | PSA Consultoria | Tecnologia / TI | 51-200 | Rio de Janeiro | Petrópolis | Consultoria | Professional | Ativo | 577 | 10 | 18 | 94.3 | 0.1667 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Paschoa Sociedade de Advogados | Jurídico | 11-50 | São Paulo | São Paulo | Empresa | Premium IA | expiring60 | 967 | 10 | 61 | 140.2 | 0.1111 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Pasteur Cosmiatria | Serviços | 51-200 | Rio Grande do Sul | Porto Alegre | Empresa | Premium | Contrato Vencido | 539 | 10 | 54 | 39 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | People Plan | RH / Recrutamento | 51-200 | Santa Catarina | Palhoça | Consultoria | Premium IA | expiring15 | 2137 | 9.9 | 68 | 110.6 | 0.35 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Peróxidos do Brasil | Indústria / Manufatura | 51-200 | Paraná | Curitiba | Empresa | Professional | Ativo | 724.05 | 10 | 55 | 87.3 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Pitaya Vagas | RH / Recrutamento | Sem classificação | Bahia | Teixeira de Freitas | Consultoria | Professional | Contrato Vencido | 445.7 | 7 | 43 | 62 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | PotencialRH | RH / Recrutamento | 11-50 | São Paulo | São Paulo | Consultoria | ULTRA | Ativo | 1638.03 | 7.4 | 97 | 118.5 | 0.1148 | Coordenadora de RH | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), Outro ATS (Sistema de recrutamento e seleção) | Melhor gerenciamento dos projetos e otimização do tempo | Alto impacto | Otimização de processos | Auxiliar na otimização do tempo de triagem no linkedin através de ferramentas que sejam ligadas ao site | 9.0 \| 7.0 | 9.0 \| 7.0 | Kanban, Base de talentos, Relatórios Gerais, Templates de mensagens, Motivos de reprovação, Extensão Linkedin, Ações em massa na base de talentos, Ações em massa no processo seletivo, Histórico da vaga, Histórico do candidato, Integração com Google Sheets, Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Tags de candidatos, Fluxo de aprovação de vagas \| Kanban, Base de talentos, Relatórios Gerais, Templates de mensagens, Motivos de reprovação, Extensão Linkedin, Ações em massa na base de talentos, Ações em massa no processo seletivo, Histórico da vaga, Histórico do candidato, Integração com Google Sheets, Solicitação de informações para candidatos, Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Tags de candidatos, Fluxo de aprovação de vagas \| Kanban, Rê (IA da Recrutei), Base de talentos, Portal de vagas, Scorecard, Templates de mensagens, Integrações, Extensão Linkedin, Ações em massa na base de talentos, Ações em massa no processo seletivo, Histórico da vaga, Histórico do candidato, Integração com Google Sheets, Automações, Mensagens via Whatsapp para candidatos, Comentários nos perfis de candidatos, Tags de candidatos, Fluxo de aprovação de vagas | Eu não conseguiria trabalhar. \| Não conseguiria trabalhar direito. \| seria grande para quem utiliza esse ATS | Pesquisa via google | Custo benefício | 81 a 90% \| 71 a 80% | 4.0 \| 3.0 | 5.0 \| 3.0 | Exportar dados de candidatos de maneira personalizada. \| Conseguir adicionar candidato pela extensão do LinkedIn em vagas congeladas/confidenciais. \| selecionar as informações que desejássemos que fossem na planilha do sheets |
|  | Primer Gestão de RH | RH / Recrutamento | 11-50 | Rio Grande do Sul | Gravataí | Consultoria | ULTRA | Ativo | 2398.85 | 10 |  |  |  | Coordenadora de Recrutamento | Consultoria de R&S / RPO |  |  | Outro ATS (Sistema de recrutamento e seleção) | As facilidades como geração de parecer técnico através da Rê e Fit de aderência que auxiliam muito no dia a dia da consultoria | Alto impacto | Recrutei poupa muito tempo para o recrutamento e tempo é dinheiro . | O sistema é muito abrangente mesmo, hoje o que é possível ser resolvido via ATS já está atendido |  |  |  |  |  |  |  |  |  |  |
|  | Priscila Rosa Desenvolvimento Humano | RH / Recrutamento | 51-200 | São Paulo | São Paulo | Consultoria | Professional | Ativo | 616.9 | 10 | 24 | 12 | 1 | Sócia-fundadora | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | Otimizar a base de currículos e os processos seletivos | Impacto moderado | Melhor visualização e gestão do processo seletivo, por meio de kanban, canais de divulgação e comunicação com candidatos. | No caso de candidatos que se candidatam a mais de uma vaga, eu gostaria de ver as minhas anotações de vagas anteriores na vaga atual em que eles se candidatam, para entender se vale a pena avançar ou não e quais os pontos de alerta. |  |  |  |  |  |  |  |  |  |  |
|  | Prolins It Solution | Tecnologia / TI | 51-200 | Ceará | Fortaleza | Empresa | Professional | Contrato Vencido | 399 | 10 | 31 | 26.7 | 0.6667 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Pronutra do Brasil Comércio e Indústria Ltda | Agro / Energia | 51-200 | Santa Catarina | Palhoça | Empresa | Premium IA | expiring15 | 1153.11 | 10 | 21 | 166.2 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | QUIMASSA | Construção / Infraestrutura | 501-1.000 | São Paulo | Campinas | Empresa | ULTRA | Ativo | 3110.64 | 8.3 |  | 117.1 | 0.2468 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Qualificar TI | Tecnologia / TI | 51-200 | Distrito Federal | Brasília | Empresa | ULTRA | Ativo | 1700 | 8.4 | 77 | 65.8 | 0.3562 | Analista de Contratos  \| Analista de contratos \| Gerente de PMO e Governança | Empresa (contratação interna) | Prestação de Serviços  \| Tecnologia da Informação \| Tecnologia | 201 a 500 | Não tínhamos processo estruturado \| Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, LinkedIn Recruiter \| E-mail e pastas compartilhadas | Visão estratégica da empresa \| Otimização do processo e facilidade no uso da ferramenta \| Simplificidade do processo de recrutamento e seleção. | Alto impacto \| Transformou nosso processo \| Transformou nosso processo | Sistema prático e eficaz para capitação de colaboradores. \| Facilidade e otimização do processo \| Menos é mais! Uma solução completa, simples e que cumpre seu propósito. | Selecionar os perfis adequados e inadequados  \| Nada a declarar \| Gestão de Capacity do time |  |  |  |  |  |  |  |  |  |  |
|  | Quantum Logistics | Transporte / Logística | 51-200 | Santa Catarina | Itajaí | Empresa | ULTRA | Contrato Vencido | 743.5 | 7.8 | 84 | 63.5 | 0.3571 | Head of Human Resources | Empresa (contratação interna) | Comercio Exterior | 51 a 200 | Planilhas (Excel / Google Sheets) | Ter um sistema que permita os gestores acompanhar o fluxo do processo | Pouco impacto | Tecnologia | Ter relatórios que permitam mostrar as fases do processo, principalmente o hunting. |  |  |  |  |  |  |  |  |  |  |
|  | Química Anastacio | Indústria / Manufatura | 201-500 | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 1577.8 | 9.5 | 14 | 295.1 | 0.0526 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RAQUEL EVANGELISTA DA CRUZ BORGES | RH / Recrutamento | 51-200 | Goiás | Goiânia | Consultoria | ULTRA | Contrato Vencido | 740 | 9 | 67 | 21.8 | 0.8421 | Headhunter | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets) | O Disc | Impacto moderado | O Disc deles é bom! | Infelizmente a plataforma não é eficiente na busca ativa de candidatos aptos para as vagas, poucos cadastros que tem de fato um perfil bom. Só uso para o cadastro e Disc. Para divulgar, utilizo outros mecanismos. |  |  |  |  |  |  |  |  |  |  |
|  | RB DESENVOLVIMENTO PROFISSIONAL  E GERENCIAL | Consultoria Empresarial | Sem classificação | Pernambuco | Recife | Consultoria | Premium | Contrato Vencido | 359.5 | 9.4 | 60 | 56.5 | 0.5192 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RC CARD | Tecnologia / TI | 11-50 | Goiás | Goiânia | Empresa | ULTRA | Ativo | 1677.7 | 9.2 | 89 | 57.1 | 0.3333 | Analista de RH | Empresa (contratação interna) | Financeira/ Cartões/Emprestimos | 51 a 200 | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, Não tínhamos processo estruturado | Tornar a gestão dos processos mais estruturada e levantar os indicadores. | Alto impacto | Ótima para a realizar a gestão dos seus processos seletivos. | Trazer os gráficos DISC mais detalhados, os candidatos tem níveis de dominância, influência , estabilidade e conformidade diferentes e acabam se enquadrando no mesmo perfil. |  |  |  |  |  |  |  |  |  |  |
|  | RH FAMA | Tecnologia / TI | Sem classificação | Ceará | Fortaleza | Empresa | Premium | Contrato Vencido | 250 | 10 | 30 | 33.7 | 0.7143 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RH Renováveis | RH / Recrutamento | 11-50 | São Paulo | Campinas | Consultoria | Premium IA | Ativo | 2024.25 | 7.1 | 100 | 57.5 | 0.2812 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RHK Consultoria em Recursos Humanos Virtual | RH / Recrutamento | 51-200 | São Paulo | Boituva | Consultoria | Professional | Ativo | 750.1 | 8 | 60 | 59.5 | 0.475 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RIALMA | Agro / Energia | Sem classificação | Distrito Federal | Brasília | Empresa | Premium IA | Contrato Vencido | 1278 | 10 | 41 | 120.2 | 0.3889 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RMC Mariano | Comércio / Varejo | 201-500 | Maranhão | Imperatriz | Empresa | Premium | expiring60 | 711 | 7 | 19 | 11 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Reallizi | Serviços Financeiros | 51-200 | Rio de Janeiro | Comendador Levy Gasparian | Empresa | Professional | Contrato Vencido | 450.12 | 9 | 39 | 36 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Recovery | Serviços Financeiros | 201-500 | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 2402.12 | 10 | 85 | 198.3 | 0.12 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Recrutamentos do Vale | RH / Recrutamento | 1-10 | Santa Catarina | Timbo | Consultoria | Premium | Contrato Vencido | 574.96 | 10 | 70 | 28.9 | 0.7391 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Rede Talent Solutions Ltda | Serviços | 11-50 | São Paulo | Campinas | Empresa | Premium IA | Contrato Vencido | 1225 | 10 | 77 | 57.6 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Regazzo Soluções em Tecnologia | Tecnologia / TI | Sem classificação | Santa Catarina | Florianópolis | Empresa | Professional | Ativo | 809.89 | 5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Regina Gregorio RH | RH / Recrutamento | 1-10 | Rio Grande do Sul | Passo Fundo | Consultoria | Professional | Ativo | 914.1 | 10 | 58 | 22.5 | 0.7143 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Revna | Tecnologia / TI | 501-1.000 | São Paulo | Campinas | Empresa | Premium | Contrato Vencido | 600 | 10 | 73 | 43.4 | 0.6829 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Rihan Consultoria | Tecnologia / TI | 51-200 | Rio Grande do Sul | Esteio | Consultoria | Premium | Contrato Vencido | 599 | 9.7 | 12 | 48 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Rosacfr Recursos Humanos | RH / Recrutamento | Sem classificação | Santa Catarina | Joinville | Consultoria | Premium IA | Ativo | 1029.5 | 8.5 | 12 | 70 | 0.2571 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Rotina Imobiliária | Imobiliário | 201-500 | Minas Gerais | Uberlândia | Empresa | ULTRA | expiring60 | 934.56 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | SERBOM ARMAZENS GERAIS FRIGORIFICOS LTDA | Transporte / Logística | 501-1.000 | São Paulo | São Paulo | Empresa | Premium IA | Contrato Vencido | 1096 | 9 | 73 | 163.8 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | SInai Consultoria e Treinamento | Consultoria Empresarial | Sem classificação | São Paulo | São Paulo | Consultoria | Premium | Contrato Vencido | 379 | 10 | 12 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | SOLUTIONS RH | RH / Recrutamento | 51-200 | Rio de Janeiro | Rio de Janeiro | Consultoria | Recrutei Pass | Contrato Vencido | 2300 | 9.1 | 100 | 48.4 | 0.5825 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Sensitera Gestão de Talentos | RH / Recrutamento | 51-200 | São Paulo | Piracicaba | Consultoria | Premium IA | Contrato Vencido | 899 | 10 | 12 | 19.3 | 0.7812 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Sheron Dalcin - Desenvolvimento Humano | RH / Recrutamento | 51-200 | Rio Grande do Sul | Canoas | Consultoria | Premium | Contrato Vencido | 417.21 | 6.5 | 86 | 111.7 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Shoebiz Comércio Ltda. | Comércio / Varejo | 501-1.000 | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 1250 | 8.5 | 72 | 60.6 | 0.4706 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Sicflux | Indústria / Manufatura | 51-200 | Santa Catarina | Araquari | Empresa | Premium IA | Ativo | 1490.28 | 10 | 89 | 61.5 | 0.4 | Supervisor de Engenharia | Empresa (contratação interna) | Industrial / ventilação | 201 a 500 | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | Centralização de informações no mesmo local | Alto impacto | Agilidade e centralização nas informações | Filtro de currículos |  |  |  |  |  |  |  |  |  |  |
|  | Sicoob COOPMIL | Serviços Financeiros | 51-200 | São Paulo | São Paulo | Empresa | Premium | Contrato Vencido | 319.2 | 10 | 17 | 35 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Singulari Consultoria | Serviços | 11-50 | Amazonas | Manaus | Empresa | Professional | Ativo | 708.6 | 10 | 50 | 88.9 | 0.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | SkillUp RH | RH / Recrutamento | 51-200 | São Paulo | São Paulo | Consultoria | ULTRA | Ativo | 1055.7 | 9.4 | 69 | 47.1 | 0.4545 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Smart Leilões | Imobiliário | 11-50 | Minas Gerais | Nova Lima | Empresa | Premium IA | Contrato Vencido | 967 | 5 | 24 | 152.3 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Spin Inovações Imobiliárias | Imobiliário | 51-200 | Rio de Janeiro | Niterói | Empresa | Premium | Contrato Vencido | 509 | 9 | 26 | 32 | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Staffer Talentos e Tecnologia LTDA | Tecnologia / TI | 51-200 | São Paulo | São José dos Campos | Consultoria | ULTRA | Ativo | 1450 | 10 |  | 116.3 | 0.2258 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Stephany Susan Consultoria de RH | Consultoria Empresarial | 51-200 | Pernambuco | Paulista | Consultoria | Professional | Contrato Vencido | 505 | 10 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Supermercado Sertanejo Ltda | Hotelaria / Alimentação / Lazer | 51-200 | Santa Catarina | Pouso Redondo | Empresa | Premium | Contrato Vencido | 549.15 | 9 | 22 | 9 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Sushi Premium ZS ALIMENTOS | Hotelaria / Alimentação / Lazer | Sem classificação | Rio de Janeiro | Rio de Janeiro | Empresa | Premium IA | Contrato Vencido | 1495 | 10 | 70 | 43.8 | 0.6207 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | TERRA VIVA | Agro / Energia | 1.001-5.000 | São Paulo | Santo Antônio de Posse | Empresa | Premium IA | expiring60 | 1646 | 9.7 | 78 | 147.5 | 0.4706 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | THERA Consulting | Tecnologia / TI | 201-500 | São Paulo | Barueri | Empresa | Premium IA | Contrato Vencido | 2727 | 9.3 | 24 | 16.2 | 0.8468 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | THX Logtech | Transporte / Logística | 51-200 | Paraná | São José dos Pinhais | Startup | Professional | expiring60 | 979.6 | 10 |  | 46.9 | 0.625 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | TOPTALENT | RH / Recrutamento | 1-10 | Santa Catarina | Blumenau | Consultoria | Professional | Contrato Vencido | 440 | 10 | 52 | 15.9 | 0.8649 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | TSE Engenharia e Automação | Construção / Infraestrutura | 501-1.000 | Goiás | Goiânia | Empresa | ULTRA | Contrato Vencido | 3588 | 7 | 91 | 90.6 | 0.1912 | Analista de RH Sr | Empresa (contratação interna) | Engenharia Elétrica e Automação | 501 a 1000 | Planilhas (Excel / Google Sheets), Não tínhamos processo estruturado | Conheci a recrutei em uma consultoria, então tive o prazer de trazer para empresa que estou atualmente. | Transformou nosso processo | Sensacional, gostei bastante da plataforma desde a primeira vez que tive acesso, ela é completa e didática. | Hoje a recrutei é bem completa, gosto bastante e, até o momento, não vi algo que poderia melhorar no meu dia a dia. |  |  |  |  |  |  |  |  |  |  |
|  | Talents Consultoria | RH / Recrutamento | 51-200 | Amazonas | Manaus | Consultoria | Premium | Contrato Vencido | 499 | 9.9 | 69 | 171.1 | 0.2338 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Talentu Recrutamento e Seleção Ltda. | RH / Recrutamento | Sem classificação | São Paulo | São Paulo | Consultoria | ULTRA | Ativo | 2000 | 10 |  |  |  | Tech Recruiter | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | A Recrutei trouxe mais facilidade para gerenciar nossos processos seletivos, principalmente em relação a organização de candidatos, etapas, clientes... | Transformou nosso processo | É o único ATS que centraliza tudo o que um RH precisa: postagem de vagas, triagem com IA, automações, banco de talentos integrado, suporte rápido, design intuitivo e soluções completas. | Acredito que a melhoria nos filtros dentro das vagas seria ideal. Na maior parte das vezes, gostaria de filtrar candidatos pelos recruiters que cadastraram eles na plataforma via extensão do LinkedIn, porém essa funcionalidade ainda não funciona. |  |  |  |  |  |  |  |  |  |  |
|  | Tekne promoções de Vendas | Serviços | 51-200 | Goiás | Luziânia | Empresa | ULTRA | Ativo | 1350 | 10 | 86 | 38 | 0.4848 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | The One Hospital | Saúde | 51-200 | Distrito Federal | Brasília | Empresa | ULTRA | Ativo | 1084.7 | 9.7 |  | 195.1 | 0.1 | Especialista em RH | Empresa (contratação interna) | Hospital | 51 a 200 | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas, LinkedIn Recruiter | Recebemos boas referências. | Transformou nosso processo | Uma plataforma que facilita a vida de qualquer RH! | Disponibilizar roteiro de entrevistas por cargo, fluxo de dias da abertura da vaga até o fechamento... |  |  |  |  |  |  |  |  |  |  |
|  | TopCorpus | Serviços | 11-50 | São Paulo | São José dos Campos | Empresa | Professional | Ativo | 577 | 10 | 33 | 113.5 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | UCM Business Solutions | Consultoria Empresarial | 51-200 | São Paulo | São Paulo | Consultoria | Premium | Contrato Vencido | 459 | 10 | 84 | 134.8 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Uniplastic | Indústria / Manufatura | 51-200 | São Paulo | Limeira | Empresa | ULTRA | Ativo | 1350 | 10 |  | 48.3 | 0.4167 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | V12 Consulting | Indústria / Manufatura | 11-50 | São Paulo | Jundiaí | Consultoria | Premium IA | expiring30 | 1349 | 9.2 | 91 | 61.3 | 0.5455 | Headunter | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets) | Facilidade | Alto impacto | Bom sistema | Tempo de atualização | 9 | 9 | Base de talentos, Perguntas personalizadas, Comentários nos perfis de candidatos, Classificação de candidatos (estrelas), Fluxo de aprovação de vagas | muito grande |  |  | 81 a 90% | 4 | 4 | sim |
|  | VITTORE Partners | RH / Recrutamento | 51-200 | São Paulo | São Paulo | Consultoria | Premium IA | Contrato Vencido | 1168.83 | 10 | 57 | 88.3 | 0.2632 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Vale Vitória | Imobiliário | 51-200 | São Paulo | Barueri | Empresa | ULTRA | Ativo | 1336.1 | 9.2 | 63 | 38.8 | 0.625 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | WK Technology | Tecnologia / TI | 51-200 | Santa Catarina | Florianópolis | Consultoria | ULTRA | Ativo | 1298 | 8.2 | 14 | 71.2 | 0.45 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | allPrime Group | Indústria / Manufatura | 11-50 | Paraná | Capanema | Consultoria | Premium IA | Ativo | 1993.5 | 10 | 100 | 20.3 | 0.8009 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | luzcon digital ltda | Tecnologia / TI | 51-200 | São Paulo | Osasco | Empresa | Premium IA | Ativo | 870.3 | 10 | 68 | 41.6 | 0.7551 |  |  |  |  |  |  |  |  |  | 10 | 10 | Base de talentos | 50% do meu serviço | internet | pela base de currículo | 41 a 50% | 5 | 5 | não |
|  | millennium cobrancas | Serviços Financeiros | 201-500 | São Paulo | Várzea Paulista | Empresa | Premium IA | Contrato Vencido | 1795 | 9.8 | 30 | 70 | 0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Ônix Assessoria Aduaneira | Comércio / Varejo | Sem classificação | São Paulo | São Paulo | Empresa | Start | Contrato Vencido | 129 | 8.5 | 15 | 271.5 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Full Sales System | RH / Recrutamento | Sem classificação | Rio de Janeiro | Rio de Janeiro | Consultoria | ULTRA | Ativo | 1600 | 10 | 99 | 79 | 0.3333 | Coordenadora de RH | Consultoria de R&S / RPO |  |  | LinkedIn Recruiter | Banco de talento e organização no processo em formato kaban | Transformou nosso processo | A recrutrei é completa! Inclusive sigo indicando de olhos fechados e alguns clientes já fecharam parcerias. | Centralização do histórico do candidato entre vagas (indicando se já foi entrevistado ou contratado), evitando duplicidade de abordagens, junto com um sistema de ‘red flags’ visível para o time. Além disso, filtros geográficos mais precisos no hunting, permitindo segmentação por bairros ou regiões dentro da cidade. |  |  |  |  |  |  |  |  |  |  |
|  | ARTLINE | Comércio / Varejo |  | Sergipe | Aracaju | Empresa | Premium IA | Ativo | 1350 | 10 |  | 32.6 | 0.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Adilis | Serviços |  | São Paulo | São Paulo | Empresa | Premium | Contrato Vencido | 399 | 9.9 | 12 | 71 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | C A da Silva terceirização e gestão de pessoas RH | Sem classificação |  | Rio de Janeiro | Rio de Janeiro | Consultoria | Professional | Ativo | 675 |  |  | 11 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | C2S Contact2sale | Tecnologia / TI |  | São Paulo | São Paulo | Startup | ULTRA | Ativo | 1506 |  | 76 | 198.8 | 0.0556 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | CAPITAL INVEST | Serviços Financeiros |  | São Paulo | Campinas | Empresa | Professional | Contrato Vencido | 341.01 |  |  | 21.8 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | CAVAN PRÉ MOLDADO | Indústria / Manufatura |  | São Paulo | São Paulo | Empresa | Premium IA | Ativo | 1096.9 |  |  | 210.7 | 0.2632 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Colégio Status | Educação |  | Mato Grosso do Sul | Campo Grande | Empresa | Premium IA | Ativo | 711 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Consultoria Leader | Sem classificação |  | São Paulo | São Paulo | Consultoria | Professional | Ativo | 577 |  |  | 1 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Cooperativa Cergrand | Agro / Energia | 51-200 | Mato Grosso do Sul | Dourados | Empresa | Premium IA | Ativo | 695.7 | 9.5 |  | 58 | 0.4444 | Coordenadora de RH | Empresa (contratação interna) | Cooperativa de energização rural | 51 a 200 | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | Agilidade no processo e criação de banco de talentos | Alto impacto | A Recrutei é uma plataforma prática e estratégica que conecta empresas aos talentos certos, otimizando o processo de recrutamento com agilidade e inteligência. | Eliminar totalmente o retrabalho operacional no recrutamento, centralizando triagem, comunicação com candidatos e feedbacks em um único fluxo automatizado e inteligente. |  |  |  |  |  |  |  |  |  |  |
|  | Cresol Pioneira | Serviços Financeiros | 201-500 | Paraná | Dois Vizinhos | Empresa | Professional | Ativo | 914.1 | 10 |  | 9.3 | 1 | Analista de Gente e Gestão | Empresa (contratação interna) | Cooperativa de Crédito | 201 a 500 | Planilhas (Excel / Google Sheets), Outro ATS (Sistema de recrutamento e seleção), LinkedIn Recruiter | Padronizar, organizar e criar um histórico de vagas e candidatos para facilitar nossa rotina diária. | Alto impacto | Diria que é uma empresa prestativa e organizada, sempre sendo muito solicita nos momentos em que precisamos de assistência. | Possibilitar a busca dos candidatos que cadastramos através do CPF e bloqueio da criação de novo cadastro que tenha o mesmo CPF incluso. |  |  |  |  |  |  |  |  |  |  |
|  | Engelmig Energia | Agro / Energia |  | Minas Gerais | Manhuaçu | Empresa | Premium IA | expiring15 | 2214.6 | 8.7 | 100 | 126 | 0.1961 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Epson Engenharia Ltda | Construção / Infraestrutura | 51-200 | São Paulo | São Paulo | Empresa | Professional | Ativo | 341.01 |  | 13 | 3 | 1 | Gerente de RH | Empresa (contratação interna) | Construção Civil | 51 a 200 | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | Tive a oportunidade de conhecer vocês através da Incicle. | Impacto moderado | Organização na gestão | Fazer contato com as faculdades para conseguir estagiários. |  |  |  |  |  |  |  |  |  |  |
|  | GC Silva | Serviços |  | Piauí | Floriano | Empresa | Professional | Ativo | 340.2 |  |  | 20.1 | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | GRUPO JB | Saúde |  | Mato Grosso | Cuiabá | Empresa | Premium IA | Ativo | 823.23 | 10 | 13 | 38 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Atine | Sem classificação |  | São Paulo | Campinas | Consultoria | Start | Contrato Vencido | 299 |  | 17 | 12 | 1 |  |  |  |  |  |  |  |  |  | 7 | 7 | Kanban, Portal de vagas, Compartilhamento de perfis, Área de clientes, Perguntas personalizadas, Scorecard, Templates de mensagens, Motivos de reprovação, Perfis de acesso, Gerenciar equipe, Integrações, Widget de vagas, Ações em massa no processo seletivo, Histórico da vaga, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Contratação de candidato, Comentários nos perfis de candidatos, Classificação de candidatos (estrelas) | Impacto considerável | Google | Na época por valor | 61 a 70% | 4 | 3 | Inclusão de testes (lógica, matemática, personalizado, etc) |
|  | Grupo Rotele | Transporte / Logística |  | Mato Grosso do Sul | Campo Grande | Empresa | Premium IA | Ativo | 790.92 |  |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Grupo Voyzer | Sem classificação |  | Rio Grande do Sul | Carazinho | Empresa | Professional | Ativo | 656.8 |  | 23 | 35 | 0.75 |  |  |  |  |  |  |  |  |  | 8 | 8 | Kanban, Portal de vagas, Compartilhamento de perfis, Templates de mensagens, Histórico da vaga, Mensagens via Whatsapp para candidatos, Solicitação de informações para candidatos, Recrutest (avaliação comportamental), Classificação de candidatos (estrelas), Fluxo de aprovação de vagas | Gostamos da plataforma, é bem prática, se deixasse de existir seria uma pena! |  |  | 81 a 90% | 4 | 4 | Sim. Gostaríamos que a divulgação das vagas fossem direcionadas ao país e cidade correta, pois já tivemos várias vagas com candidatos de outras localidades que não era a cidade informada, não sei se é algo da Recrutei ou dos locais divulgadores da vaga, enfim, tivemos até o país incorreto.   Também gostaria de sugerir que quando nós compartilharmos os perfis dos candidatos aos nossos líderes/clientes, que eles pudessem ver todas as etapas do processo (comentários, avaliações, etc), sem nós ter que compartilhar o link com eles. Somente acessando a plataforma ficasse disponível a eles, tudo centralizado em um único canal, pois hoje precisamos compartilhar via e-mail.  Layout da página, poderia ser mais moderno. |
|  | HR Office Consultoria | Sem classificação |  | Minas Gerais | Belo Horizonte | Consultoria | Premium IA | Ativo | 1366.1 | 10 |  | 16.3 | 0.6667 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Hubert Imóveis e Administracão LTDA | Imobiliário |  | São Paulo | São Paulo | Empresa | Premium IA | Contrato Vencido | 1824.9 | 10 | 86 | 88 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Inovação RH Gestão de Pessoas | Sem classificação |  | Rio Grande do Sul | Caxias do Sul | Consultoria | Start | Ativo | 147.39 | 6 | 21 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Insignare Desenvolvimento Profissional | Sem classificação |  | São Paulo | São Bernardo do Campo | Consultoria | Professional | Contrato Vencido | 686.65 | 6 | 86 | 70.3 | 0.3846 | Psicóloga, proprietária | Consultoria de R&S / RPO |  |  | Planilhas (Excel / Google Sheets), E-mail e pastas compartilhadas | Praticidade, funcionalidade e agilidade por concentrar todas as informações na plataforma | Alto impacto | Facilidade na gestão e divulgação das vagas e contato com candidatos. No entanto, por vezes filtros e sugestão de candidatos parecem a Catho só volume sem qualidade ou CV qualificado. | - melhorar ou ampliar o filtro de busca para planos básicos. Menos IA mais humanos, prefiro e confio mais quando faço a busca e qualificação dos currículos, mas sempre recebo a mensagem pra contratar a IA para ampliar as buscas.  - registrar como histórico o envio de mensagem por whatsapp, o básico dia, horário e usuário que enviou, não precisa ter o texto em si somente sinalizar que o contato foi feito. |  |  |  |  |  |  |  |  |  |  |
|  | Instituto Hortense | Educação | 51-200 | Minas Gerais | Uberlândia | ONG | Premium | Contrato Vencido | 799.9 | 9.7 | 49 | 37.9 | 0.4483 | Coordenadora de Gente e Gestão | Empresa (contratação interna) | Educação | 51 a 200 | Outro ATS (Sistema de recrutamento e seleção) | Decisão interna por outra gestão | Alto impacto | É uma excelente plataforma de apoio | Uso da IA na otimização dos currículos. |  |  |  |  |  |  |  |  |  |  |
|  | K2 Indústria e Comércio Ltda | Comércio / Varejo |  | Santa Catarina | Blumenau | Empresa | Recrutei Pass | Contrato Vencido | 1500 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Liderare RH | Sem classificação |  | São Paulo | Barueri | Consultoria | Professional | Ativo | 754.6 |  |  | 236 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Loop inovação em RH | Sem classificação |  | Minas Gerais | Ipatinga | Consultoria | Premium | Contrato Vencido | 501.1 | 5 | 65 | 62.8 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | MAISTODOS | Serviços Financeiros | 201-500 | São Paulo | Ribeirão Preto | Empresa | ULTRA | Ativo | 1855 |  |  | 3 | 1 | Analista de Pessoas & Cultura | Empresa (contratação interna) | Fintech | 201 a 500 | Outro ATS (Sistema de recrutamento e seleção) | o avanço da I.A e a usabilidade da ferramenta | Alto impacto | Facilitador | Perfis mais assertivos se inscrevendo nas posições |  |  |  |  |  |  |  |  |  |  |
|  | MHC Marketing Eventos Entretenimento LTDA | Eventos |  | São Paulo | São Paulo | Empresa | Professional | Ativo | 1146 |  |  | 30.1 | 0.5882 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | MULLER & PREI | Construção / Infraestrutura |  | Paraná | Curitiba | Empresa | Premium IA | Ativo | 1166.5 |  |  | 15.3 | 0.9333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Maxco Store | Comércio / Varejo |  | Espírito Santo | Serra | Empresa | Premium | Contrato Vencido | 485.1 |  | 68 | 115.3 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Mioche Mens Wear | Comércio / Varejo |  | Paraíba | Campina Grande | Empresa | Premium IA | Contrato Vencido | 989 | 4 | 40 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | MoveOn | Sem classificação |  | São Paulo | Santana de Parnaíba | Consultoria | Professional | Churn | 706 | 10 | 80 | 112.8 | 0.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | On-B Conceito em Rh | Sem classificação |  | São Paulo | São José do Rio Preto | Consultoria | ULTRA | Contrato Vencido | 1349.9 | 8.4 | 75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Partner Consultoria | Sem classificação |  | Pernambuco | Recife | Consultoria | Professional | Contrato Vencido | 360 | 8.5 | 66 | 67.8 | 0.3333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Point S | Indústria / Manufatura |  | São Paulo | São Paulo | Empresa | ULTRA | Ativo | 1484 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | QUINTA DA OLIVA - FOZ | Hotelaria / Alimentação / Lazer |  | Paraná | Cascavel | Empresa | Premium IA | Ativo | 758.61 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | RESOLUTHIS CONSULTORIA E GESTÃO EMPRESARIAL LTDA. | Sem classificação |  | Roraima | Porto Velho | Consultoria | Professional | Ativo | 468 |  | 24 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | SIGA CARREIRA | Sem classificação |  | Santa Catarina | Florianópolis | Consultoria | Professional | Contrato Vencido | 550 |  | 72 |  |  |  |  |  |  |  |  |  |  |  | 8 | 8 | Portal de vagas, Área de clientes, Histórico do candidato, Contratação de candidato, Recrutest (avaliação comportamental), Comentários nos perfis de candidatos, Classificação de candidatos (estrelas) | perder o banco de dados. | google, pesquisando | por conta do perfil disc, pela disponibilização do relatorio gratuito e pelo preço também. | 81 a 90% | 4 | 3 | filtro dentro da vaga, função promover a vaga. |
|  | SLN FLEX Construções e Engenharia LTDA | Construção / Infraestrutura |  | São Paulo | Cotia | Empresa | Professional | Contrato Vencido | 370 |  | 48 | 97 | 0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Siga Fibra | Tecnologia / TI |  | Ceará | Fortaleza | Empresa | Professional | Contrato Vencido | 577 | 10 | 52 | 58 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Singularis RH | Sem classificação |  | Santa Catarina | Blumenau | Consultoria | Premium | Contrato Vencido | 715 | 8.1 | 100 | 51.7 | 0.4779 |  |  |  |  |  |  |  |  |  | 10 | 10 | Base de talentos, Portal de vagas, Compartilhamento de perfis, Área de clientes, Perguntas personalizadas, Scorecard, Motivos de reprovação | Impactaria grandemente nos processos seletivos que realizamos |  |  | 81 a 90% | 5 | 5 | Não |
|  | TK Seleção de Talentos | Sem classificação |  | Santa Catarina | São José | Consultoria | ULTRA | Ativo | 1506 | 10 |  | 83.5 | 0.5333 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Thompson Gestão de Pessoas | Sem classificação |  | Minas Gerais | Uberlândia | Consultoria | ULTRA | Ativo | 860 | 10 | 29 | 45.9 | 0.7647 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | VOA Hotéis | Tecnologia / TI |  | Rio de Janeiro | Rio de Janeiro | Startup | Premium | Contrato Vencido | 450 | 8.1 | 34 | 253.7 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Varejão das fabricas | Comércio / Varejo |  | São Paulo | Mogi Guaçu | Empresa | Professional | Ativo | 577 |  | 43 | 9 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | slabware | Tecnologia / TI |  | Espírito Santo | Vitória | Startup | Professional | Ativo | 278.1 |  |  | 76.3 | 0.1429 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |


## Aba: Dados por Segmento

| col1 | 1 — Faixa de Colaboradores | col3 | col4 | col5 | col6 | col7 | col8 | col9 | col10 | col11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | 1-10 | 8 | 0.0317 | 8293.36 | 1036.67 | 0.0294 | 9.9625 | 55.8 | 30.0625 | 0.7097 |
|  | 11-50 | 28 | 0.1111 | 31499.21 | 1124.9718 | 0.1117 | 8.4107 | 58.7619 | 95.684 | 0.4178 |
|  | 51-200 | 96 | 0.381 | 90678.51 | 944.5678 | 0.3215 | 9.2779 | 53.939 | 83.6964 | 0.4255 |
|  | 201-500 | 26 | 0.1032 | 28742.94 | 1105.4977 | 0.1019 | 9.4375 | 62 | 112.145 | 0.4522 |
|  | 501-1.000 | 12 | 0.0476 | 19416.05 | 1618.0042 | 0.0688 | 9.1667 | 76.3636 | 89.3583 | 0.3157 |
|  | 1.001-5.000 | 9 | 0.0357 | 27050.4 | 3005.6 | 0.0959 | 8.0444 | 81.2222 | 88.8444 | 0.4285 |
|  | 5.001-10.000 | 5 | 0.0198 | 17237.97 | 3447.594 | 0.0611 | 7.52 | 65.25 | 111.48 | 0.3315 |
|  | +10.000 | 1 | 0.004 | 3000 | 3000 | 0.0106 | 9.8 | 96 | 63.2 | 0.4848 |
|  | Sem classificação | 27 | 0.1071 | 22791.46 | 844.1281 | 0.0808 | 9.1 | 45.9048 | 68.3636 | 0.4729 |
|  | 2 — Setor |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | RH / Recrutamento | 66 | 0.2619 | 71114.25 | 1077.4886 | 0.2521 | 9.1 | 60.2414 | 63.9034 | 0.5131 |
|  | Tecnologia / TI | 36 | 0.1429 | 39402.43 | 1094.5119 | 0.1397 | 9.1794 | 54.6333 | 106.497 | 0.3402 |
|  | Indústria / Manufatura | 22 | 0.0873 | 27420.6 | 1246.3909 | 0.0972 | 9.34 | 65.5882 | 107.3842 | 0.3372 |
|  | Construção / Infraestrutura | 13 | 0.0516 | 21557.91 | 1658.3008 | 0.0764 | 8.81 | 57.3636 | 94.7692 | 0.3967 |
|  | Transporte / Logística | 9 | 0.0357 | 14037.62 | 1559.7356 | 0.0498 | 9.25 | 63 | 73.4375 | 0.4462 |
|  | Saúde | 9 | 0.0357 | 15374.71 | 1708.3011 | 0.0545 | 8.95 | 69.4 | 155.5714 | 0.2358 |
|  | Agro / Energia | 12 | 0.0476 | 13918.61 | 1159.8842 | 0.0493 | 9.0667 | 60.6667 | 107.0182 | 0.2974 |
|  | Comércio / Varejo | 12 | 0.0476 | 11159.6 | 929.9667 | 0.0396 | 8.4667 | 46.25 | 68.5556 | 0.5492 |
|  | Serviços | 12 | 0.0476 | 10374.29 | 864.5242 | 0.0368 | 9.0091 | 57.3 | 49.8364 | 0.4478 |
|  | Serviços Financeiros | 8 | 0.0317 | 10968.76 | 1371.095 | 0.0389 | 9.3833 | 51.6 | 64.4625 | 0.5105 |
|  | Consultoria Empresarial | 7 | 0.0278 | 3980.62 | 568.66 | 0.0141 | 9.9143 | 40.1667 | 53.375 | 0.6715 |
|  | Imobiliário | 7 | 0.0278 | 9852.22 | 1407.46 | 0.0349 | 7.6 | 59.8 | 87.1333 | 0.4198 |
|  | Hotelaria / Alimentação / Lazer | 7 | 0.0278 | 6515.96 | 930.8514 | 0.0231 | 8.9 | 50.2 | 57.18 | 0.5527 |
|  | Educação | 5 | 0.0198 | 2807.1 | 561.42 | 0.01 | 7.425 | 27.6667 | 75.5 | 0.5661 |
|  | Contabilidade | 4 | 0.0159 | 5183.2 | 1295.8 | 0.0184 | 10 | 51 | 215 | 0.4 |
|  | Jurídico | 3 | 0.0119 | 3243.79 | 1081.2633 | 0.0115 | 10 | 72 | 85.9333 | 0.2251 |
|  | Eventos | 3 | 0.0119 | 2977.3 | 992.4333 | 0.0106 | 10 | 54 | 62.3333 | 0.4248 |
|  | 3 — Estado |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | São Paulo | 94 | 0.373 | 132081.04 | 1405.1174 | 0.4683 | 9.0741 | 64.411 | 88.7271 | 0.421 |
|  | Minas Gerais | 30 | 0.119 | 32340.81 | 1078.027 | 0.1147 | 8.99 | 67.3478 | 73.6923 | 0.5036 |
|  | Santa Catarina | 28 | 0.1111 | 29638.59 | 1058.5211 | 0.1051 | 8.4731 | 58.8261 | 88.6696 | 0.4238 |
|  | Rio de Janeiro | 14 | 0.0556 | 14065.91 | 1004.7079 | 0.0499 | 9.4 | 59.4545 | 83.2385 | 0.4077 |
|  | Paraná | 14 | 0.0556 | 13802.76 | 985.9114 | 0.0489 | 9.45 | 68.5714 | 45.8182 | 0.6213 |
|  | Rio Grande do Sul | 12 | 0.0476 | 11339.15 | 944.9292 | 0.0402 | 8.9091 | 41.5455 | 78.7 | 0.415 |
|  | Pernambuco | 12 | 0.0476 | 7928.9 | 660.7417 | 0.0281 | 9.6583 | 44.3333 | 64.53 | 0.4549 |
|  | Goiás | 5 | 0.0198 | 7954.7 | 1590.94 | 0.0282 | 9.04 | 78 | 56.9 | 0.4303 |
|  | Distrito Federal | 6 | 0.0238 | 6410.16 | 1068.36 | 0.0227 | 7.9333 | 32.2 | 211.2 | 0.2658 |
|  | Espírito Santo | 7 | 0.0278 | 4696.37 | 670.91 | 0.0166 | 9.16 | 37.8333 | 70.9333 | 0.4543 |
|  | Amazonas | 4 | 0.0159 | 3280.65 | 820.1625 | 0.0116 | 9.7 | 37.25 | 90.1 | 0.4446 |
|  | Bahia | 4 | 0.0159 | 3606.97 | 901.7425 | 0.0128 | 9.25 | 39.75 | 123.35 | 0.3471 |
|  | Mato Grosso do Sul | 4 | 0.0159 | 2596.62 | 649.155 | 0.0092 | 7.75 | 42 | 43.9667 | 0.5648 |
|  | Sergipe | 3 | 0.0119 | 2728 | 909.3333 | 0.0097 | 10 | 36 | 56.1667 | 0.4111 |
|  | Ceará | 3 | 0.0119 | 1226 | 408.6667 | 0.0043 | 10 | 37.6667 | 39.4667 | 0.4603 |
|  | Mato Grosso | 2 | 0.0079 | 2043.23 | 1021.615 | 0.0072 | 8.5 | 29 | 75.5 | 0.0952 |
|  | Rondônia | 2 | 0.0079 | 1179.25 | 589.625 | 0.0042 | 9.9 | 25.5 | 125.85 | 0.2337 |
|  | Paraíba | 1 | 0.004 | 989 | 989 | 0.0035 | 4 | 40 | 0 | 0 |
|  | Tocantins | 1 | 0.004 | 850 | 850 | 0.003 | 9.8 | 98 | 141.8 | 0.25 |
|  | Rio Grande do Norte | 1 | 0.004 | 636.2 | 636.2 | 0.0023 | 10 | 13 | 0 | 0 |
|  | Maranhão | 1 | 0.004 | 711 | 711 | 0.0025 | 7 | 19 | 11 | 1 |
|  | Piauí | 1 | 0.004 | 340.2 | 340.2 | 0.0012 | 0 | 0 | 20.1 | 0.8 |
|  | Roraima | 1 | 0.004 | 468 | 468 | 0.0017 | 0 | 24 | 0 | 0 |
|  | Amapá | 1 | 0.004 | 577 | 577 | 0.002 | 9.3 | 0 | 0 | 0 |
|  | Alto Paraná | 1 | 0.004 | 577 | 577 | 0.002 | 10 | 0 | 0 | 0 |
|  | 4 — Tipo de Empresa |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | Empresa | 144 | 0.5714 | 175953.23 | 1221.8974 | 0.6238 | 8.9677 | 57.5905 | 92.3712 | 0.3988 |
|  | Consultoria | 96 | 0.381 | 94761.91 | 987.1032 | 0.336 | 9.0944 | 57.0247 | 63.9321 | 0.5194 |
|  | Startup | 7 | 0.0278 | 7970.81 | 1138.6871 | 0.0283 | 8.84 | 66.8 | 129.5857 | 0.2215 |
|  | ONG | 4 | 0.0159 | 2711.46 | 677.865 | 0.0096 | 9.925 | 52.6667 | 132.4333 | 0.5939 |
|  | Governo | 1 | 0.004 | 670.1 | 670.1 | 0.0024 | 10 | 16 | 143 | 0 |
|  | 5 — Plano |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | Premium IA | 70 | 0.2778 | 91567.14 | 1308.102 | 0.3246 | 9.2781 | 56.8846 | 81.2032 | 0.4287 |
|  | ULTRA | 54 | 0.2143 | 103092.16 | 1909.1141 | 0.3655 | 9.0157 | 72.6341 | 101.1917 | 0.3954 |
|  | Professional | 67 | 0.2659 | 40424.64 | 603.3528 | 0.1433 | 8.8463 | 48.087 | 85.7364 | 0.4569 |
|  | Premium | 48 | 0.1905 | 32171.43 | 670.2381 | 0.1141 | 9.083 | 52.3409 | 66.8854 | 0.4659 |
|  | Recrutei Pass | 7 | 0.0278 | 13459.75 | 1922.8214 | 0.0477 | 8.7667 | 93.1667 | 66.25 | 0.4702 |
|  | Start | 6 | 0.0238 | 1352.39 | 225.3983 | 0.0048 | 8.1 | 27.3333 | 86 | 0.5536 |
|  | 6 — Faixa de NPS |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | Promotores (9-10) | 165 | 0.6548 | 167606.68 | 1015.7981 | 0.5942 | 9.8412 | 55.7209 | 81.8643 | 0.4384 |
|  | Passivos (7-8) | 42 | 0.1667 | 66179.32 | 1575.6981 | 0.2346 | 7.9738 | 64.4615 | 96.9846 | 0.3971 |
|  | Detratores (0-6) | 20 | 0.0794 | 28317.06 | 1415.853 | 0.1004 | 4.63 | 60.4444 | 93.2882 | 0.3062 |
|  | 7 — Faixa Candidatos/Vaga |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | < 15 cand/vaga | 22 | 0.0873 | 21798.73 | 990.8514 | 0.0773 | 9.3667 | 24.6 | 8.4182 | 0.9765 |
|  | 15-30 cand/vaga | 24 | 0.0952 | 22746.05 | 947.7521 | 0.0806 | 9.6619 | 56.3 | 21.7542 | 0.7828 |
|  | 30-50 cand/vaga | 37 | 0.1468 | 35722.61 | 965.4759 | 0.1266 | 9.3257 | 57.6897 | 40.9811 | 0.5272 |
|  | > 50 cand/vaga | 134 | 0.5317 | 171215.13 | 1277.7249 | 0.607 | 8.775 | 63.8667 | 119.0201 | 0.2648 |
|  | 8 — Faixa % Vagas Ruins |  |  |  |  |  |  |  |  |  |
|  | Segmento | Nº Clientes | % Clientes | MRR Total (R$) | MRR Médio (R$) | % MRR | NPS Médio | Healthscore Médio | Cand/Vaga Médio | % Vagas Ruins Médio |
|  | ≤ 20% (Excelente) | 29 | 0.1151 | 35975.03 | 1240.5183 | 0.1275 | 8.8259 | 64.7308 | 130.4966 | 0.1407 |
|  | 21-40% (Bom) | 61 | 0.2421 | 77981.6 | 1278.3869 | 0.2765 | 8.6458 | 66.7636 | 100.4803 | 0.3027 |
|  | 41-60% (Regular) | 47 | 0.1865 | 62199.67 | 1323.3972 | 0.2205 | 8.7136 | 67.2632 | 68.9426 | 0.494 |
|  | > 60% (Ruim) | 59 | 0.2341 | 57990.87 | 982.8961 | 0.2056 | 9.5857 | 44.9787 | 21.3864 | 0.8388 |


## Aba: Scoring Segmentos

| col1 | 3A — Score por Faixa de Colaboradores | col3 | col4 | col5 | col6 | col7 | col8 | col9 | col10 | col11 | col12 | col13 | col14 | col15 | col16 | col17 | col18 | col19 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Segmento | Score % Vagas Ruins | Score % MRR | (Nº Cli - removido) | Score HS | Score NPS |  | SCORE TOTAL | TIER | Cand/Vaga Médio | % Vagas Ruins (duplicado) | MRR Total (R$) | → Score VR: % Vagas Ruins | Nº Clientes (duplicado) | → Score MRR: % do MRR | Nº Clientes (removido do score) | → Score HS: Healthscore Médio | → Score NPS: NPS Médio |
|  | 1-10 funcionários | 1 | 5 | — | 4 | 10 |  | 3.9 | Fora do ICP | 28.3 | 0.7013 | 8293.36 | 0.7013 | 8 | 0.0294 | 8 | 55.8 | 10 |
|  | 11-50 funcionários | 6 | 9 | — | 4 | 7 |  | 6.25 | Potencial | 95.7 | 0.3947 | 31499.21 | 0.3947 | 28 | 0.1117 | 28 | 58.8 | 8.4 |
|  | 51-200 funcionários | 4 | 10 | — | 4 | 9 |  | 5.95 | Potencial | 75.9 | 0.4691 | 90678.51 | 0.4691 | 96 | 0.3215 | 96 | 53.8 | 9.3 |
|  | 201-500 funcionários | 8 | 9 | — | 5 | 9 |  | 7.6 | ICP | 133.2 | 0.2945 | 28742.94 | 0.2945 | 26 | 0.1019 | 26 | 62 | 9.4 |
|  | 501-1.000 funcionários | 7 | 7 | — | 7 | 9 |  | 7.3 | ICP | 89.4 | 0.3431 | 19416.05 | 0.3431 | 12 | 0.0688 | 12 | 76.4 | 9.2 |
|  | 1.001-5.000 funcionários | 4 | 8 | — | 9 | 7 |  | 6.5 | Potencial | 88.8 | 0.4676 | 27050.4 | 0.4676 | 9 | 0.0959 | 9 | 81.2 | 8 |
|  | 5.001-10.000 funcionários | 8 | 7 | — | 5 | 5 |  | 6.6 | Potencial | 171.2 | 0.2175 | 17237.97 | 0.2175 | 5 | 0.0611 | 5 | 65.2 | 7.5 |
|  | +10.000 funcionários | 4 | 4 | — | 10 | 10 |  | 6.4 | Potencial | 63.2 | 0.4848 | 3000 | 0.4848 | 1 | 0.0106 | 1 | 96 | 9.8 |
|  | 3B — Score por Setor |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Segmento | Score % Vagas Ruins | Score % MRR | (Nº Cli - removido) | Score HS | Score NPS |  | SCORE TOTAL | TIER | Cand/Vaga Médio | % Vagas Ruins (duplicado) | MRR Total (R$) | → Score VR: % Vagas Ruins | Nº Clientes (duplicado) | → Score MRR: % do MRR | Nº Clientes (removido do score) | → Score HS: Healthscore Médio | → Score NPS: NPS Médio |
|  | RH / Recrutamento | 3 | 10 | — | 5 | 9 |  | 5.8 | Potencial | 63.9 | 0.5131 | 71114.25 | 0.5131 | 66 | 0.2521 | 66 | 60.2 | 9.1 |
|  | Tecnologia / TI | 7 | 9 | — | 4 | 9 |  | 6.95 | Potencial | 106.5 | 0.3402 | 39402.43 | 0.3402 | 36 | 0.1397 | 36 | 54.6 | 9.2 |
|  | Comércio / Varejo | 3 | 6 | — | 3 | 7 |  | 4.2 | Fora do ICP | 68.6 | 0.5492 | 11159.6 | 0.5492 | 12 | 0.0396 | 12 | 46.2 | 8.5 |
|  | Construção / Infraestrutura | 6 | 8 | — | 4 | 7 |  | 6.05 | Potencial | 94.8 | 0.3967 | 21557.91 | 0.3967 | 13 | 0.0764 | 13 | 57.4 | 8.8 |
|  | Indústria / Manufatura | 7 | 8 | — | 5 | 9 |  | 7 | ICP | 107.4 | 0.3372 | 27420.6 | 0.3372 | 22 | 0.0972 | 22 | 65.6 | 9.3 |
|  | Transporte / Logística | 5 | 6 | — | 5 | 9 |  | 5.8 | Potencial | 73.4 | 0.4462 | 14037.62 | 0.4462 | 9 | 0.0498 | 9 | 63 | 9.2 |
|  | Consultoria Empresarial | 2 | 4 | — | 3 | 10 |  | 3.85 | Fora do ICP | 53.4 | 0.6715 | 3980.62 | 0.6715 | 7 | 0.0141 | 7 | 40.2 | 9.9 |
|  | Agro / Energia | 8 | 6 | — | 5 | 9 |  | 7 | ICP | 107 | 0.2974 | 13918.61 | 0.2974 | 12 | 0.0493 | 12 | 60.7 | 9.1 |
|  | Serviços Financeiros | 3 | 6 | — | 4 | 9 |  | 4.75 | Fora do ICP | 64.5 | 0.5105 | 10968.76 | 0.5105 | 8 | 0.0389 | 8 | 51.6 | 9.4 |
|  | Saúde | 8 | 7 | — | 5 | 7 |  | 6.9 | Potencial | 155.6 | 0.2358 | 15374.71 | 0.2358 | 9 | 0.0545 | 9 | 69.4 | 8.9 |
|  | Imobiliário | 5 | 6 | — | 4 | 5 |  | 4.95 | Fora do ICP | 87.1 | 0.4198 | 9852.22 | 0.4198 | 7 | 0.0349 | 7 | 59.8 | 7.6 |
|  | Hotelaria / Alimentação / Lazer | 3 | 5 | — | 4 | 7 |  | 4.25 | Fora do ICP | 57.2 | 0.5527 | 6515.96 | 0.5527 | 7 | 0.0231 | 7 | 50.2 | 8.9 |
|  | Contabilidade | 6 | 4 | — | 4 | 10 |  | 5.7 | Potencial | 215 | 0.4 | 5183.2 | 0.4 | 4 | 0.0184 | 4 | 51 | 10 |
|  | Jurídico | 8 | 4 | — | 7 | 10 |  | 7.25 | ICP | 85.9 | 0.2251 | 3243.79 | 0.2251 | 3 | 0.0115 | 3 | 72 | 10 |
|  |  |  | 2 | — |  |  |  | 0.4 |  |  |  |  |  |  |  |  |  |  |
|  | Educação | 3 | 2 | — | 1 | 5 |  | 2.6 | Fora do ICP | 75.5 | 0.5661 | 2807.1 | 0.5661 | 5 | 0.01 | 5 | 27.7 | 7.4 |
|  | Eventos | 5 | 4 | — | 4 | 10 |  | 5.3 | Potencial | 62.3 | 0.4248 | 2977.3 | 0.4248 | 3 | 0.0106 | 3 | 54 | 10 |
|  |  |  | 2 | — |  |  |  | 0.4 |  |  |  |  |  |  |  |  |  |  |
|  | Serviços | 5 | 6 | — | 4 | 9 |  | 5.55 | Potencial | 49.8 | 0.4478 | 10374.29 | 0.4478 | 12 | 0.0368 | 12 | 57.3 | 9 |
|  | 3C — Score por Tipo de Empresa |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Segmento | Score % Vagas Ruins | Score % MRR | (Nº Cli - removido) | Score HS | Score NPS |  | SCORE TOTAL | TIER | Cand/Vaga Médio | % Vagas Ruins (duplicado) | MRR Total (R$) | → Score VR: % Vagas Ruins | Nº Clientes (duplicado) | → Score MRR: % do MRR | Nº Clientes (removido do score) | → Score HS: Healthscore Médio | → Score NPS: NPS Médio |
|  | Empresa | 6 | 10 | — | 4 | 9 |  | 6.75 | Potencial | 92.4 | 0.3988 | 175953.23 | 0.3988 | 144 | 0.6238 | 144 | 57.6 | 9 |
|  | Consultoria | 3 | 10 | — | 4 | 9 |  | 5.55 | Potencial | 63.9 | 0.5194 | 94761.91 | 0.5194 | 96 | 0.336 | 96 | 57 | 9.1 |
|  | Startup | 8 | 5 | — | 5 | 7 |  | 6.5 | Potencial | 129.6 | 0.2215 | 7970.81 | 0.2215 | 7 | 0.0283 | 7 | 66.8 | 8.8 |
|  | ONG | 3 | 2 | — | 4 | 10 |  | 4.1 | Fora do ICP | 132.4 | 0.5939 | 2711.46 | 0.5939 | 4 | 0.0096 | 4 | 52.7 | 9.9 |
|  | Governo | 5 | 2 | — | 1 | 10 |  | 4.15 | Fora do ICP | 143 | 0 | 670.1 | 0 | 1 | 0.0024 | 1 | 16 | 10 |
|  | 3D — Score por Plano |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Segmento | Score % Vagas Ruins | Score % MRR | (Nº Cli - removido) | Score HS | Score NPS |  | SCORE TOTAL | TIER | Cand/Vaga Médio | % Vagas Ruins (duplicado) | MRR Total (R$) | → Score VR: % Vagas Ruins | Nº Clientes (duplicado) | → Score MRR: % do MRR | Nº Clientes (removido do score) | → Score HS: Healthscore Médio | → Score NPS: NPS Médio |
|  | ULTRA | 6 | 10 | — | 7 | 9 |  | 7.5 | ICP | 101.2 | 0.3954 | 103092.16 | 0.3954 | 54 | 0.3655 | 54 | 72.6 | 9 |
|  | Premium IA | 5 | 10 | — | 4 | 9 |  | 6.35 | Potencial | 81.2 | 0.4287 | 91567.14 | 0.4287 | 70 | 0.3246 | 70 | 56.9 | 9.3 |
|  | Professional | 4 | 9 | — | 3 | 7 |  | 5.2 | Potencial | 85.7 | 0.4569 | 40424.64 | 0.4569 | 67 | 0.1433 | 67 | 48.1 | 8.8 |
|  | Premium | 4 | 9 | — | 4 | 9 |  | 5.75 | Potencial | 66.9 | 0.4659 | 32171.43 | 0.4659 | 48 | 0.1141 | 48 | 52.3 | 9.1 |
|  | Recrutei Pass | 4 | 6 | — | 10 | 7 |  | 6.35 | Potencial | 66.2 | 0.4702 | 13459.75 | 0.4702 | 7 | 0.0477 | 7 | 93.2 | 8.8 |
|  | Start | 3 | 2 | — | 1 | 7 |  | 2.9 | Fora do ICP | 86 | 0.5536 | 1352.39 | 0.5536 | 6 | 0.0048 | 6 | 27.3 | 8.1 |
|  | 3E — Score por Estado (Top 10) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Segmento | Score % Vagas Ruins | Score % MRR | (Nº Cli - removido) | Score HS | Score NPS |  | SCORE TOTAL | TIER | Cand/Vaga Médio | % Vagas Ruins (duplicado) | MRR Total (R$) | → Score VR: % Vagas Ruins | Nº Clientes (duplicado) | → Score MRR: % do MRR | Nº Clientes (removido do score) | → Score HS: Healthscore Médio | → Score NPS: NPS Médio |
|  | São Paulo | 5 | 10 | — | 5 | 9 |  | 6.6 | Potencial | 88.7 | 0.421 | 132081.04 | 0.421 | 94 | 0.4683 | 94 | 64.4 | 9.1 |
|  | Minas Gerais | 3 | 9 | — | 5 | 9 |  | 5.6 | Potencial | 73.7 | 0.5036 | 32340.81 | 0.5036 | 30 | 0.1147 | 30 | 67.3 | 9 |
|  | Santa Catarina | 5 | 9 | — | 4 | 7 |  | 5.85 | Potencial | 88.7 | 0.4238 | 29638.59 | 0.4238 | 28 | 0.1051 | 28 | 58.8 | 8.5 |
|  | Rio de Janeiro | 5 | 6 | — | 4 | 9 |  | 5.55 | Potencial | 83.2 | 0.4077 | 14065.91 | 0.4077 | 14 | 0.0499 | 14 | 59.5 | 9.4 |
|  | Paraná | 2 | 6 | — | 5 | 10 |  | 4.75 | Fora do ICP | 45.8 | 0.6213 | 13802.76 | 0.6213 | 14 | 0.0489 | 14 | 68.6 | 9.5 |
|  | Rio Grande do Sul | 5 | 6 | — | 3 | 7 |  | 5 | Potencial | 78.7 | 0.415 | 11339.15 | 0.415 | 12 | 0.0402 | 12 | 41.5 | 8.9 |
|  | Pernambuco | 4 | 5 | — | 3 | 10 |  | 4.85 | Fora do ICP | 64.5 | 0.4549 | 7928.9 | 0.4549 | 12 | 0.0281 | 12 | 44.3 | 9.7 |
|  | Goiás | 5 | 5 | — | 7 | 9 |  | 6.1 | Potencial | 56.9 | 0.4303 | 7954.7 | 0.4303 | 5 | 0.0282 | 5 | 78 | 9 |
|  | Distrito Federal | 8 | 5 | — | 2 | 5 |  | 5.45 | Potencial | 211.2 | 0.2658 | 6410.16 | 0.2658 | 6 | 0.0227 | 6 | 32.2 | 7.9 |
|  | Espírito Santo | 4 | 4 | — | 2 | 9 |  | 4.25 | Fora do ICP | 70.9 | 0.4543 | 4696.37 | 0.4543 | 7 | 0.0166 | 7 | 37.8 | 9.2 |
|  | 3F — Score por Faixa de Candidatos/Vaga |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Segmento | Score % Vagas Ruins | Score % MRR | (Nº Cli - removido) | Score HS | Score NPS |  | SCORE TOTAL | TIER | Cand/Vaga Médio | % Vagas Ruins (duplicado) | MRR Total (R$) | → Score VR: % Vagas Ruins | Nº Clientes (duplicado) | → Score MRR: % do MRR | Nº Clientes (removido do score) | → Score HS: Healthscore Médio | → Score NPS: NPS Médio |
|  | < 15 cand/vaga | 1 | 8 | — | 1 | 9 |  | 3.6 | Fora do ICP | 8.4 | 0.9765 | 21798.73 | 0.9765 | 22 | 0.0773 | 22 | 24.6 | 9.4 |
|  | 15-30 cand/vaga | 1 | 8 | — | 4 | 10 |  | 4.5 | Fora do ICP | 21.8 | 0.7828 | 22746.05 | 0.7828 | 24 | 0.0806 | 24 | 56.3 | 9.7 |
|  | 30-50 cand/vaga | 3 | 9 | — | 4 | 9 |  | 5.35 | Potencial | 41 | 0.5272 | 35722.61 | 0.5272 | 37 | 0.1266 | 37 | 57.7 | 9.3 |
|  | > 50 cand/vaga | 8 | 10 | — | 5 | 7 |  | 7.5 | ICP | 119 | 0.2648 | 171215.13 | 0.2648 | 134 | 0.607 | 134 | 63.9 | 8.8 |


## Aba: Dashboard ICP

| col1 | PERFIL ICP IDENTIFICADO | col3 | col4 | col5 | col6 | col7 | col8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | Melhor faixa de colaboradores | 201-500 funcionários | 7.6 |  |  |  |  |
|  | Melhor setor | Jurídico | 7.25 |  |  |  |  |
|  | Melhor tipo de empresa | Empresa | 6.75 |  |  |  |  |
|  | Melhor plano | ULTRA | 7.5 |  |  |  |  |
|  | Melhor estado | São Paulo | 6.6 |  |  |  |  |
|  | Melhor faixa de atração | > 50 cand/vaga | 7.5 |  |  |  |  |
|  | MÉTRICAS DO ICP |  |  |  |  |  |  |
|  | Dimensão | Segmento Vencedor | Nº Clientes | NPS Médio | Healthscore Médio | % Vagas Ruins | % MRR |
|  | Faixa de Colaboradores | 201-500 funcionários | 26 | 9.4 | 62 | 0.2945 | 0.1019 |
|  | Setor | Jurídico | 3 | 10 | 72 | 0.2251 | 0.0115 |
|  | Tipo de Empresa | Empresa | 144 | 9 | 57.6 | 0.3988 | 0.6238 |
|  | Plano | ULTRA | 54 | 9 | 72.6 | 0.3954 | 0.3655 |
|  | Estado | São Paulo | 94 | 9.1 | 64.4 | 0.421 | 0.4683 |
|  | Faixa de Atração | > 50 cand/vaga | 134 | 8.8 | 63.9 | 0.2648 | 0.607 |
|  | RESUMO TEXTUAL |  |  |  |  |  |  |
|  | O ICP da Recrutei é: Empresa do setor de Jurídico, com 201-500 funcionários, em São Paulo, plano ULTRA. Atração: > 50 cand/vaga. |  |  |  |  |  |  |
|  | ANTI-ICP |  |  |  |  |  |  |
|  | Pior faixa de colaboradores | 1-10 funcionários | 3.9 |  |  |  |  |
|  | Pior setor |  | 0.4 |  |  |  |  |
|  | Pior tipo de empresa | ONG | 4.1 |  |  |  |  |
|  | Pior plano | Start | 2.9 |  |  |  |  |
|  | Pior estado | Espírito Santo | 4.25 |  |  |  |  |
|  | Estes segmentos devem ser desqualificados ou tratados como oportunistas, não como foco de marketing e vendas. |  |  |  |  |  |  |
|  | OPORTUNIDADES |  |  |  |  |  |  |
|  | Análise | Segmento | Tipo |  |  |  |  |
|  | → | Agro / Energia | Risco de churn — MRR alto, Healthscore abaixo da média |  |  |  |  |
|  | → | Consultoria Empresarial | Potencial de upsell — NPS alto (≥9.5), MRR abaixo da média |  |  |  |  |
|  | → | Saúde | Potencial de upsell — NPS alto (≥9.5), MRR abaixo da média |  |  |  |  |
|  | → | Hotelaria / Alimentação / Lazer | Potencial de upsell — NPS alto (≥9.5), MRR abaixo da média |  |  |  |  |
|  | → | Jurídico | Potencial de upsell — NPS alto (≥9.5), MRR abaixo da média |  |  |  |  |
|  | → | Eventos | Potencial de upsell — NPS alto (≥9.5), MRR abaixo da média |  |  |  |  |
|  | → | Serviços | Potencial de upsell — NPS alto (≥9.5), MRR abaixo da média |  |  |  |  |
|  | → | > 50 cand/vaga | Potencial de upgrade — Alta atração (64% MRR), verificar distribuição por plano |  |  |  |  |


## Aba: Legenda Individual

| col1 | MRR (R$) — Faixas de Score | col3 |
| --- | --- | --- |
|  | Faixa | Score |
|  | Sem MRR / Inativo | 0 |
|  | < R$200 | 2 |
|  | R$200 - R$399 | 4 |
|  | R$400 - R$599 | 5 |
|  | R$600 - R$799 | 6 |
|  | R$800 - R$999 | 7 |
|  | R$1.000 - R$1.499 | 8 |
|  | R$1.500 - R$1.999 | 9 |
|  | ≥ R$2.000 | 10 |
|  | % Vagas Ruins — Faixas de Score |  |
|  | Faixa | Score |
|  | ≤ 5% | 10 |
|  | 6% - 10% | 9 |
|  | 11% - 15% | 8 |
|  | 16% - 20% | 7 |
|  | 21% - 25% | 6 |
|  | 26% - 30% | 5 |
|  | 31% - 40% | 3 |
|  | 41% - 50% | 2 |
|  | > 50% | 1 |
|  | Sem dados | 5 |
|  | NPS — Faixas de Score |  |
|  | Faixa | Score |
|  | ≥ 9 | 10 |
|  | 8 - 8.9 | 9 |
|  | 7 - 7.9 | 7 |
|  | 5 - 6.9 | 5 |
|  | 3 - 4.9 | 3 |
|  | < 3 | 1 |
|  | Sem dados | 5 |
|  | Healthscore — Faixas de Score |  |
|  | Faixa | Score |
|  | ≥ 90 | 10 |
|  | 80 - 89 | 9 |
|  | 70 - 79 | 8 |
|  | 60 - 69 | 7 |
|  | 50 - 59 | 6 |
|  | 40 - 49 | 5 |
|  | 30 - 39 | 4 |
|  | 20 - 29 | 3 |
|  | 10 - 19 | 2 |
|  | < 10 | 1 |
|  | Sem dados | 5 |
|  | Classificação TIER |  |
|  | SCORE TOTAL | TIER |
|  | ≥ 7.0 | ICP |
|  | 5.0 - 6.99 | Potencial |
|  | < 5.0 | Fora do ICP |


## Aba: Pesos Individual

| col1 | PESOS — SCORING INDIVIDUAL | col3 | col4 |
| --- | --- | --- | --- |
|  | Dimensão | Peso | Descrição |
|  | MRR (R$) | 20 | Valor mensal recorrente |
|  | % Vagas Ruins | 40 | Percentual de vagas com problemas |
|  | NPS | 15 | Net Promoter Score médio |
|  | Healthscore | 25 | Score de saúde do cliente |
|  | TOTAL | 100 |  |


## Aba: Scoring Individual

| Nº | Nome | MRR (R$) | Score MRR | % Vagas Ruins | Score VR | NPS | Score NPS | Healthscore | Score HS | SCORE TOTAL | TIER | Setor | Colaboradores | Estado | Tipo Empresa | Plano |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Aena Brasil | 3120 | 10 | 0.087 | 10 | 9.2 | 9 | 93 | 10 | 9.85 | ICP | Construção / Infraestrutura | 5.001-10.000 | São Paulo | Empresa | Premium IA |
| 2 | DIPECARR | 1689.1 | 8 | 0 | 10 | 10 | 10 | 81 | 9 | 9.35 | ICP | Indústria / Manufatura | 201-500 | São Paulo | Empresa | Premium IA |
| 3 | Hubert Imóveis e Administracão LTDA | 1824.9 | 8 | 0 | 10 | 10 | 10 | 86 | 9 | 9.35 | ICP | Imobiliário |  | São Paulo | Empresa | Premium IA |
| 4 | Recovery | 2402.12 | 9 | 0.12 | 9 | 10 | 10 | 85 | 9 | 9.15 | ICP | Serviços Financeiros | 201-500 | São Paulo | Empresa | ULTRA |
| 5 | Gestão e Propósito | 1305.57 | 7 | 0.175 | 9 | 9.8 | 10 | 92 | 10 | 9 | ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | ULTRA |
| 6 | Engelmig Energia | 2214.6 | 9 | 0.1961 | 9 | 8.7 | 7 | 100 | 10 | 8.95 | ICP | Agro / Energia |  | Minas Gerais | Empresa | Premium IA |
| 7 | TSE Engenharia e Automação | 3588 | 10 | 0.1912 | 9 | 7 | 5 | 91 | 10 | 8.85 | ICP | Construção / Infraestrutura | 501-1.000 | Goiás | Empresa | ULTRA |
| 8 | Digisystem | 6498.1 | 10 | 0.207 | 8 | 8.7 | 7 | 100 | 10 | 8.75 | ICP | Tecnologia / TI | 1.001-5.000 | São Paulo | Empresa | ULTRA |
| 9 | Itacorda Industria e Comercio de  Cordas Ltda | 649 | 5 | 0 | 10 | 9 | 9 | 88 | 9 | 8.6 | ICP | Indústria / Manufatura | 201-500 | Santa Catarina | Empresa | ULTRA |
| 10 | SERBOM ARMAZENS GERAIS FRIGORIFICOS LTDA | 1096 | 7 | 0 | 10 | 9 | 9 | 73 | 7 | 8.5 | ICP | Transporte / Logística | 501-1.000 | São Paulo | Empresa | Premium IA |
| 11 | PotencialRH | 1638.03 | 8 | 0.1148 | 9 | 7.4 | 5 | 97 | 10 | 8.45 | ICP | RH / Recrutamento | 11-50 | São Paulo | Consultoria | ULTRA |
| 12 | CRP TECH S.A | 850 | 6 | 0.25 | 8 | 9.8 | 10 | 98 | 10 | 8.4 | ICP | Tecnologia / TI | 201-500 | Tocantins | Empresa | Professional |
| 13 | Incorpore RH | 802 | 6 | 0.1795 | 9 | 9 | 9 | 88 | 9 | 8.4 | ICP | RH / Recrutamento | 51-200 | Minas Gerais | Consultoria | Professional |
| 14 | Mouragro | 446.5 | 4 | 0.2 | 9 | 10 | 10 | 98 | 10 | 8.4 | ICP | Agro / Energia | 201-500 | Minas Gerais | Empresa | Premium IA |
| 15 | Full Sales System | 1600 | 8 | 0.3333 | 7 | 10 | 10 | 99 | 10 | 8.4 | ICP | RH / Recrutamento | Sem classificação | Rio de Janeiro | Consultoria | ULTRA |
| 16 | CONVERGÊNCIA TELEINFORMÁTICA LTDA | 577 | 5 | 0.1579 | 9 | 10 | 10 | 86 | 9 | 8.35 | ICP | Tecnologia / TI | 51-200 | São Paulo | Empresa | Professional |
| 17 | Humaniza RH | 620.9 | 5 | 0.1818 | 9 | 10 | 10 | 84 | 9 | 8.35 | ICP | RH / Recrutamento | 51-200 | Pernambuco | Consultoria | Premium IA |
| 18 | MoveOn | 706 | 5 | 0.2 | 9 | 10 | 10 | 80 | 9 | 8.35 | ICP |  |  | São Paulo | Consultoria | Professional |
| 19 | PROSUL | 1477 | 7 | 0.2 | 9 | 10 | 10 | 75 | 7 | 8.25 | ICP | Construção / Infraestrutura | 501-1.000 | Santa Catarina | Empresa | ULTRA |
| 20 | RH Renováveis | 2024.25 | 9 | 0.2812 | 8 | 7.1 | 5 | 100 | 10 | 8.25 | ICP | RH / Recrutamento | 11-50 | São Paulo | Consultoria | Premium IA |
| 21 | Armco do Brasil | 1311.7 | 7 | 0.3 | 8 | 9 | 9 | 86 | 9 | 8.2 | ICP | Indústria / Manufatura | 501-1.000 | São Paulo | Empresa | ULTRA |
| 22 | Emiteaí Soluções em Tecnologia | 1345.9 | 7 | 0.0625 | 10 | 8.6 | 7 | 75 | 7 | 8.2 | ICP | Transporte / Logística | 51-200 | Santa Catarina | Startup | Premium IA |
| 23 | Maxxi | 908.6 | 6 | 0.08 | 10 | 7.5 | 5 | 80 | 9 | 8.2 | ICP | Tecnologia / TI | 51-200 | São Paulo | Empresa | ULTRA |
| 24 | Meso Carreira e Gestão LTDA | 1150 | 7 | 0.3205 | 7 | 9.6 | 10 | 100 | 10 | 8.2 | ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Recrutei Pass |
| 25 | Agência Recrutar | 750 | 6 | 0.25 | 8 | 10 | 10 | 89 | 9 | 8.15 | ICP | RH / Recrutamento | 51-200 | Rio de Janeiro | Consultoria | Premium |
| 26 | Estaleiro Navship | 3279.8 | 10 | 0.2222 | 8 | 5 | 3 | 91 | 10 | 8.15 | ICP | Indústria / Manufatura | 1.001-5.000 | Santa Catarina | Empresa | ULTRA |
| 27 | Blips | 2892.21 | 9 | 0.2143 | 8 | 7.5 | 5 | 87 | 9 | 8 | ICP | Serviços Financeiros | 51-200 | Minas Gerais | Startup | ULTRA |
| 28 | Grupo Luta Pela Vida | 934.56 | 6 | 0.3333 | 7 | 10 | 10 | 92 | 10 | 8 | ICP | Saúde | 201-500 | Minas Gerais | ONG | ULTRA |
| 29 | Lello | 3496.17 | 10 | 0.4202 | 5 | 10 | 10 | 100 | 10 | 8 | ICP | Imobiliário | 501-1.000 | São Paulo | Empresa | ULTRA |
| 30 | RC CARD | 1677.7 | 8 | 0.3333 | 7 | 9.2 | 9 | 89 | 9 | 8 | ICP | Tecnologia / TI | 11-50 | Goiás | Empresa | ULTRA |
| 31 | Azevedo Sette Advogados | 607.29 | 5 | 0.2308 | 8 | 10 | 10 | 83 | 9 | 7.95 | ICP | Jurídico | 501-1.000 | Minas Gerais | Empresa | Professional |
| 32 | Global Service Engenharia LTDA | 967 | 6 | 0 | 10 | 10 | 10 | 61 | 5 | 7.95 | ICP | Indústria / Manufatura | 51-200 | São Paulo | Empresa | Premium IA |
| 33 | Inventcloud | 1656.21 | 8 | 0.3214 | 7 | 8.5 | 7 | 97 | 10 | 7.95 | ICP | Tecnologia / TI | 51-200 | São Paulo | Empresa | ULTRA |
| 34 | AUSTER CONTABILIDADE ESTRATEGICA | 1006.6 | 7 | 0.4 | 6 | 10 | 10 | 93 | 10 | 7.8 | ICP | Contabilidade | 51-200 | Minas Gerais | Empresa | Professional |
| 35 | Equipe Certa | 1450 | 7 | 0.3768 | 6 | 10 | 10 | 90 | 10 | 7.8 | ICP | RH / Recrutamento | 51-200 | Rio de Janeiro | Consultoria | Premium |
| 36 | UCM Business Solutions | 459 | 4 | 0.25 | 8 | 10 | 10 | 84 | 9 | 7.75 | ICP | Consultoria Empresarial | 51-200 | São Paulo | Consultoria | Premium |
| 37 | Cascadura Group | 992.97 | 6 | 0.2692 | 8 | 10 | 10 | 73 | 7 | 7.65 | ICP | Indústria / Manufatura | 201-500 | Bahia | Empresa | Professional |
| 38 | Linko BR | 1912.75 | 8 | 0.2759 | 8 | 8 | 7 | 73 | 7 | 7.6 | ICP | Tecnologia / TI | 201-500 | Rio de Janeiro | Empresa | Recrutei Pass |
| 39 | MRV | 3000 | 10 | 0.4848 | 4 | 9.8 | 10 | 96 | 10 | 7.6 | ICP | Construção / Infraestrutura | +10.000 | Minas Gerais | Empresa | ULTRA |
| 40 | Paschoa Sociedade de Advogados | 967 | 6 | 0.1111 | 9 | 10 | 10 | 61 | 5 | 7.55 | ICP | Jurídico | 11-50 | São Paulo | Empresa | Premium IA |
| 41 | Sicflux | 1490.28 | 7 | 0.4 | 6 | 10 | 10 | 89 | 9 | 7.55 | ICP | Indústria / Manufatura | 51-200 | Santa Catarina | Empresa | Premium IA |
| 42 | Pasteur Cosmiatria | 539 | 5 | 0 | 10 | 10 | 10 | 54 | 4 | 7.5 | ICP | Serviços | 51-200 | Rio Grande do Sul | Empresa | Premium |
| 43 | Peróxidos do Brasil | 724.05 | 5 | 0 | 10 | 10 | 10 | 55 | 4 | 7.5 | ICP | Indústria / Manufatura | 51-200 | Paraná | Empresa | Professional |
| 44 | Singulari Consultoria | 708.6 | 5 | 0.1 | 10 | 10 | 10 | 50 | 4 | 7.5 | ICP | Serviços | 11-50 | Amazonas | Empresa | Professional |
| 45 | Siga Fibra | 577 | 5 | 0 | 10 | 10 | 10 | 52 | 4 | 7.5 | ICP | Tecnologia / TI |  | Ceará | Empresa | Professional |
| 46 | Grupo Farmaconde | 6282.27 | 10 | 0.3028 | 7 | 4.3 | 1 | 100 | 10 | 7.45 | ICP | Saúde | 5.001-10.000 | São Paulo | Empresa | Premium IA |
| 47 | Consigaz | 2801.5 | 9 | 0.4011 | 5 | 8.9 | 7 | 100 | 10 | 7.35 | ICP | Agro / Energia | 1.001-5.000 | São Paulo | Empresa | ULTRA |
| 48 | Dominik Comercio e Industria de Metais e Equipamentos Ltda | 1397.9 | 7 | 0.2222 | 8 | 10 | 10 | 67 | 5 | 7.35 | ICP | Indústria / Manufatura | 51-200 | Santa Catarina | Empresa | ULTRA |
| 49 | Fremix | 1061.5 | 7 | 0.2051 | 8 | 10 | 10 | 69 | 5 | 7.35 | ICP | Construção / Infraestrutura | 201-500 | São Paulo | Empresa | Premium IA |
| 50 | People Plan | 2137 | 9 | 0.35 | 7 | 9.9 | 10 | 68 | 5 | 7.35 | ICP | RH / Recrutamento | 51-200 | Santa Catarina | Consultoria | Premium IA |
| 51 | Química Anastacio | 1577.8 | 8 | 0.0526 | 10 | 9.5 | 10 | 14 | 1 | 7.35 | ICP | Indústria / Manufatura | 201-500 | São Paulo | Empresa | ULTRA |
| 52 | Bidweb Security IT | 689 | 5 | 0 | 10 | 10 | 10 | 48 | 3 | 7.25 | ICP | Tecnologia / TI | 51-200 | Pernambuco | Empresa | Premium |
| 53 | FourHands Brasil | 399 | 4 | 0.2857 | 8 | 10 | 10 | 70 | 7 | 7.25 | ICP | RH / Recrutamento | Sem classificação | Espírito Santo | Consultoria | Premium |
| 54 | Pronutra do Brasil Comércio e Indústria Ltda | 1153.11 | 7 | 0 | 10 | 10 | 10 | 21 | 1 | 7.15 | ICP | Agro / Energia | 51-200 | Santa Catarina | Empresa | Premium IA |
| 55 | VITTORE Partners | 1168.83 | 7 | 0.2632 | 8 | 10 | 10 | 57 | 4 | 7.1 | ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Premium IA |
| 56 | Avvio | 1077.08 | 7 | 0.3832 | 6 | 10 | 10 | 74 | 7 | 7.05 | ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Premium IA |
| 57 | Engaja Soluções Corporativas | 900 | 6 | 0.28 | 8 | 9 | 9 | 62 | 5 | 7 | ICP | RH / Recrutamento | 11-50 | São Paulo | Consultoria | Professional |
| 58 | Hospital de Amor | 2890 | 9 | 0.5985 | 3 | 9.6 | 10 | 100 | 10 | 7 | ICP | Saúde | 1.001-5.000 | São Paulo | Empresa | Recrutei Pass |
| 59 | TopCorpus | 577 | 5 | 0 | 10 | 10 | 10 | 33 | 2 | 7 | ICP | Serviços | 11-50 | São Paulo | Empresa | Professional |
| 60 | GRUPO JB | 823.23 | 6 | 0 | 10 | 10 | 10 | 13 | 1 | 6.95 | Potencial | Saúde |  | Mato Grosso | Empresa | Premium IA |
| 61 | Beagle | 1500 | 8 | 0.4302 | 5 | 8.2 | 7 | 88 | 9 | 6.9 | Potencial | Comércio / Varejo | 501-1.000 | Santa Catarina | Empresa | Recrutei Pass |
| 62 | CONECT RH | 509.15 | 5 | 0.2195 | 8 | 5.5 | 3 | 86 | 9 | 6.9 | Potencial | RH / Recrutamento | Sem classificação | Paraná | Consultoria | Premium |
| 63 | SOLUTIONS RH | 2300 | 9 | 0.5825 | 3 | 9.1 | 9 | 100 | 10 | 6.85 | Potencial | RH / Recrutamento | 51-200 | Rio de Janeiro | Consultoria | Recrutei Pass |
| 64 | AFIC - i9 Empregos | 750 | 6 | 0.2 | 9 | 10 | 10 | 33 | 2 | 6.8 | Potencial | RH / Recrutamento | Sem classificação | São Paulo | Consultoria | Premium IA |
| 65 | Qualificar TI | 1700 | 8 | 0.3562 | 6 | 8.4 | 7 | 77 | 7 | 6.8 | Potencial | Tecnologia / TI | 51-200 | Distrito Federal | Empresa | ULTRA |
| 66 | millennium cobrancas | 1795 | 8 | 0.25 | 8 | 9.8 | 10 | 30 | 2 | 6.8 | Potencial | Serviços Financeiros | 201-500 | São Paulo | Empresa | Premium IA |
| 67 | BASE Digital | 600 | 5 | 0 | 10 | 7 | 5 | 53 | 4 | 6.75 | Potencial | Tecnologia / TI | 51-200 | Rio Grande do Sul | Empresa | Premium |
| 68 | LOTERJ | 670.1 | 5 | 0 | 10 | 10 | 10 | 16 | 1 | 6.75 | Potencial | Hotelaria / Alimentação / Lazer | 51-200 | Rio de Janeiro | Governo | Premium |
| 69 | Talents Consultoria | 499 | 4 | 0.2338 | 8 | 9.9 | 10 | 69 | 5 | 6.75 | Potencial | RH / Recrutamento | 51-200 | Amazonas | Consultoria | Premium |
| 70 | Tekne promoções de Vendas | 1350 | 7 | 0.4848 | 4 | 10 | 10 | 86 | 9 | 6.75 | Potencial | Serviços | 51-200 | Goiás | Empresa | ULTRA |
| 71 | JAEPEL PAPEIS E EMBALAGENS | 599 | 5 | 0.3 | 8 | 10 | 10 | 57 | 4 | 6.7 | Potencial | Indústria / Manufatura | 501-1.000 | Goiás | Empresa | Premium |
| 72 | Sheron Dalcin - Desenvolvimento Humano | 417.21 | 4 | 0.25 | 8 | 6.5 | 3 | 86 | 9 | 6.7 | Potencial | RH / Recrutamento | 51-200 | Rio Grande do Sul | Consultoria | Premium |
| 73 | BMC | 1400 | 7 | 0.5822 | 3 | 10 | 10 | 100 | 10 | 6.6 | Potencial | Tecnologia / TI | Sem classificação | Minas Gerais | Consultoria | Premium |
| 74 | Configr | 350.36 | 4 | 0 | 10 | 10 | 10 | 12 | 1 | 6.55 | Potencial | Tecnologia / TI | 11-50 | Distrito Federal | Empresa | Professional |
| 75 | Grupo Trio Eventos e Gastronomia | 1231.3 | 7 | 0.3529 | 6 | 10 | 10 | 62 | 5 | 6.55 | Potencial | Eventos | 51-200 | São Paulo | Empresa | ULTRA |
| 76 | Adilis | 399 | 4 | 0 | 10 | 9.9 | 10 | 12 | 1 | 6.55 | Potencial | Serviços |  | São Paulo | Empresa | Premium |
| 77 | NUTRIPURA NUTRIÇÃO ANIMAL | 1220 | 7 | 0.1905 | 9 | 7 | 5 | 45 | 3 | 6.5 | Potencial | Agro / Energia | 51-200 | Mato Grosso | Empresa | Premium IA |
| 78 | Naturafrig Alimentos | 1198 | 7 | 0.1429 | 9 | 5.5 | 3 | 54 | 4 | 6.45 | Potencial | Hotelaria / Alimentação / Lazer | 5.001-10.000 | São Paulo | Empresa | Professional |
| 79 | TERRA VIVA | 1646 | 8 | 0.4706 | 4 | 9.7 | 10 | 78 | 7 | 6.45 | Potencial | Agro / Energia | 1.001-5.000 | São Paulo | Empresa | Premium IA |
| 80 | V12 Consulting | 1349 | 7 | 0.5455 | 3 | 9.2 | 9 | 91 | 10 | 6.45 | Potencial | Indústria / Manufatura | 11-50 | São Paulo | Consultoria | Premium IA |
| 81 | IntegraRH | 967 | 6 | 0.54 | 3 | 10 | 10 | 91 | 10 | 6.4 | Potencial | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Premium IA |
| 82 | Quantum Logistics | 743.5 | 5 | 0.3571 | 6 | 7.8 | 5 | 84 | 9 | 6.4 | Potencial | Transporte / Logística | 51-200 | Santa Catarina | Empresa | ULTRA |
| 83 | MSS Transportes | 967 | 6 | 0.4 | 6 | 10 | 10 | 69 | 5 | 6.35 | Potencial | Transporte / Logística | 201-500 | Paraná | Empresa | Premium IA |
| 84 | PSA Consultoria | 577 | 5 | 0.1667 | 9 | 10 | 10 | 18 | 1 | 6.35 | Potencial | Tecnologia / TI | 51-200 | Rio de Janeiro | Consultoria | Professional |
| 85 | VOA Hotéis | 450 | 4 | 0 | 10 | 8.1 | 7 | 34 | 2 | 6.35 | Potencial | Tecnologia / TI |  | Rio de Janeiro | Startup | Premium |
| 86 | BNG METALMECÂNICA | 1558.1 | 8 | 0.0545 | 10 | 5.8 | 3 | 24 | 1 | 6.3 | Potencial | Construção / Infraestrutura | 51-200 | Espírito Santo | Empresa | Premium |
| 87 | IBR Engenharia | 1199.5 | 7 | 0.1429 | 9 | 8 | 7 | 17 | 1 | 6.3 | Potencial | Construção / Infraestrutura | 51-200 | Santa Catarina | Empresa | ULTRA |
| 88 | Acelera RH | 2914.48 | 9 | 0.5865 | 3 | 7.5 | 5 | 97 | 10 | 6.25 | Potencial | RH / Recrutamento | 11-50 | São Paulo | Consultoria | ULTRA |
| 89 | COMPSIS Computadores e Sistemas Indutria e Com Ltda | 483.44 | 4 | 0.25 | 8 | 10 | 10 | 48 | 3 | 6.25 | Potencial | Tecnologia / TI | 51-200 | São Paulo | Empresa | Professional |
| 90 | Hospital Samar | 780.25 | 6 | 0.3158 | 7 | 10 | 10 | 42 | 3 | 6.25 | Potencial | Saúde | 501-1.000 | Rondônia | Empresa | Professional |
| 91 | Instituto Mentoris | 816.76 | 6 | 0.3333 | 7 | 9.5 | 10 | 42 | 3 | 6.25 | Potencial | RH / Recrutamento | 51-200 | Minas Gerais | Consultoria | Premium IA |
| 92 | Rede Talent Solutions Ltda | 1225 | 7 | 0.5 | 4 | 10 | 10 | 77 | 7 | 6.25 | Potencial | Serviços | 11-50 | São Paulo | Empresa | Premium IA |
| 93 | ADEMAR ANTONIO MARÇAL | 870.3 | 6 | 0.2857 | 8 | 10 | 10 | 21 | 1 | 6.15 | Potencial | Agro / Energia | Sem classificação | Bahia | Empresa | Premium IA |
| 94 | Fluxxus Recursos Humanos | 399 | 4 | 0.1515 | 9 | 9.8 | 10 | 9 | 1 | 6.15 | Potencial | RH / Recrutamento | 51-200 | Rondônia | Consultoria | Professional |
| 95 | Grupo Decio | 2207 | 9 | 0.6135 | 2 | 8.1 | 7 | 98 | 10 | 6.15 | Potencial | Indústria / Manufatura | 1.001-5.000 | Minas Gerais | Empresa | Recrutei Pass |
| 96 | Grupo Ourho | 7000 | 10 | 0.5101 | 3 | 5.4 | 3 | 100 | 10 | 6.15 | Potencial | RH / Recrutamento | 1.001-5.000 | São Paulo | Consultoria | ULTRA |
| 97 | Singularis RH | 715 | 5 | 0.4779 | 4 | 8.1 | 7 | 100 | 10 | 6.15 | Potencial |  |  | Santa Catarina | Consultoria | Premium |
| 98 | Insignare Desenvolvimento Profissional | 686.65 | 5 | 0.3846 | 6 | 6 | 3 | 86 | 9 | 6.1 | Potencial |  |  | São Paulo | Consultoria | Professional |
| 99 | Kaz Formaturas | 600 | 5 | 0.3333 | 7 | 10 | 10 | 46 | 3 | 6.05 | Potencial | Eventos | 51-200 | São Paulo | Empresa | Premium |
| 100 | RIALMA | 1278 | 7 | 0.3889 | 6 | 10 | 10 | 41 | 3 | 6.05 | Potencial | Agro / Energia | Sem classificação | Distrito Federal | Empresa | Premium IA |
| 101 | Hazan Gestão de RH | 579 | 5 | 0.4091 | 5 | 7 | 5 | 80 | 9 | 6 | Potencial | RH / Recrutamento | 51-200 | Santa Catarina | Consultoria | Professional |
| 102 | allPrime Group | 1993.5 | 8 | 0.8009 | 1 | 10 | 10 | 100 | 10 | 6 | Potencial | Indústria / Manufatura | 11-50 | Paraná | Consultoria | Premium IA |
| 103 | Lucho Lacerda Consultoria | 1106.8 | 7 | 0.3333 | 7 | 9.8 | 10 | 22 | 1 | 5.95 | Potencial | RH / Recrutamento | 51-200 | Rio Grande do Sul | Consultoria | Premium IA |
| 104 | MM Consultoria RH | 809 | 6 | 0.5926 | 3 | 8.3 | 7 | 100 | 10 | 5.95 | Potencial | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Premium IA |
| 105 | Rosacfr Recursos Humanos | 1029.5 | 7 | 0.2571 | 8 | 8.5 | 7 | 12 | 1 | 5.9 | Potencial | RH / Recrutamento | Sem classificação | Santa Catarina | Consultoria | Premium IA |
| 106 | Partner Consultoria | 360 | 4 | 0.3333 | 7 | 8.5 | 7 | 66 | 5 | 5.9 | Potencial |  |  | Pernambuco | Consultoria | Professional |
| 107 | Alpha Estágio | 1000 | 7 | 0.7982 | 1 | 10 | 10 | 100 | 10 | 5.8 | Potencial | RH / Recrutamento | 51-200 | São Paulo | Empresa | Premium |
| 108 | HSBS | 1036.9 | 7 | 0.3333 | 7 | 9 | 9 | 17 | 1 | 5.8 | Potencial | Tecnologia / TI | 51-200 | Pernambuco | Empresa | Premium IA |
| 109 | Shoebiz Comércio Ltda. | 1250 | 7 | 0.4706 | 4 | 8.5 | 7 | 72 | 7 | 5.8 | Potencial | Comércio / Varejo | 501-1.000 | São Paulo | Empresa | ULTRA |
| 110 | A EXECUTIVA | 2350 | 9 | 0.7373 | 1 | 8.2 | 7 | 100 | 10 | 5.75 | Potencial | Serviços | 51-200 | São Paulo | Empresa | Premium |
| 111 | Ecovale RH | 967 | 6 | 0.66 | 2 | 10 | 10 | 85 | 9 | 5.75 | Potencial | RH / Recrutamento | 51-200 | Minas Gerais | Consultoria | Premium IA |
| 112 | ORTEP SEG ORGANIZACAO TECNICA DE PRECISAO EM SEGURANCA LTDA | 519 | 5 | 0.45 | 5 | 10 | 10 | 62 | 5 | 5.75 | Potencial | Tecnologia / TI | 51-200 | Minas Gerais | Startup | Professional |
| 113 | PLAYER CONSULTORIA | 1796 | 8 | 0.5 | 4 | 9.7 | 10 | 54 | 4 | 5.7 | Potencial | RH / Recrutamento | 1-10 | Rio Grande do Sul | Consultoria | Premium IA |
| 114 | Ônix Assessoria Aduaneira | 129 | 2 | 0 | 10 | 8.5 | 7 | 15 | 1 | 5.7 | Potencial | Comércio / Varejo | Sem classificação | São Paulo | Empresa | Start |
| 115 | LIDER MASTER RH CONSULTORIA | 299.01 | 3 | 0.2 | 9 | 5.8 | 3 | 58 | 4 | 5.65 | Potencial | RH / Recrutamento | Sem classificação | Minas Gerais | Consultoria | Professional |
| 116 | JOTANUNES CONSTRUTORA LTDA | 399 | 4 | 0.3333 | 7 | 10 | 10 | 36 | 2 | 5.6 | Potencial | Construção / Infraestrutura | 1.001-5.000 | Sergipe | Empresa | Professional |
| 117 | SkillUp RH | 1055.7 | 7 | 0.4545 | 4 | 9.4 | 9 | 69 | 5 | 5.6 | Potencial | RH / Recrutamento | 51-200 | São Paulo | Consultoria | ULTRA |
| 118 | Le Batata | 1268.1 | 7 | 1 | 1 | 9.6 | 10 | 89 | 9 | 5.55 | Potencial | Hotelaria / Alimentação / Lazer | 11-50 | Paraná | Empresa | ULTRA |
| 119 | Loop inovação em RH | 501.1 | 5 | 0.3333 | 7 | 5 | 3 | 65 | 5 | 5.5 | Potencial |  |  | Minas Gerais | Consultoria | Premium |
| 120 | Sushi Premium ZS ALIMENTOS | 1495 | 7 | 0.6207 | 2 | 10 | 10 | 70 | 7 | 5.45 | Potencial | Hotelaria / Alimentação / Lazer | Sem classificação | Rio de Janeiro | Empresa | Premium IA |
| 121 | Instituto Hortense | 799.9 | 6 | 0.4483 | 5 | 9.7 | 10 | 49 | 3 | 5.45 | Potencial | Educação | 51 a 200 | Minas Gerais | ONG | Premium |
| 122 | Contalents | 986.4 | 6 | 0.4902 | 4 | 10 | 10 | 56 | 4 | 5.3 | Potencial | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Premium IA |
| 123 | Agro+ Gestão e Negócios | 399 | 4 | 0.25 | 8 | 6 | 3 | 42 | 3 | 5.2 | Potencial | Agro / Energia | 11-50 | Mato Grosso do Sul | Empresa | Professional |
| 124 | 3AM IT Services | 567.4 | 5 | 0.5091 | 3 | 6.8 | 3 | 90 | 10 | 5.15 | Potencial | Tecnologia / TI | 201-500 | São Paulo | Empresa | Premium |
| 125 | Pitaya Vagas | 445.7 | 4 | 0.3333 | 7 | 7 | 5 | 43 | 3 | 5.1 | Potencial | RH / Recrutamento | Sem classificação | Bahia | Consultoria | Professional |
| 126 | RHK Consultoria em Recursos Humanos Virtual | 750.1 | 6 | 0.475 | 4 | 8 | 7 | 60 | 5 | 5.1 | Potencial | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Professional |
| 127 | Smart Leilões | 967 | 6 | 0.25 | 8 | 5 | 3 | 24 | 1 | 5.1 | Potencial | Imobiliário | 11-50 | Minas Gerais | Empresa | Premium IA |
| 128 | Revna | 600 | 5 | 0.6829 | 2 | 10 | 10 | 73 | 7 | 5.05 | Potencial | Tecnologia / TI | 501-1.000 | São Paulo | Empresa | Premium |
| 129 | Evoluir Recruiter | 504 | 5 | 0.55 | 3 | 8.8 | 7 | 73 | 7 | 5 | Potencial | RH / Recrutamento | 11-50 | Minas Gerais | Consultoria | Premium |
| 130 | Instituto CNA | 319.2 | 4 | 0.25 | 8 | 0 | 5 | 17 | 1 | 5 | Potencial | Educação | 11-50 | Distrito Federal | Empresa | Professional |
| 131 | Age Telecom | 1677.9 | 8 | 0.5 | 4 | 9.5 | 10 | 14 | 1 | 4.95 | Fora do ICP | Tecnologia / TI | 51-200 | Distrito Federal | Empresa | Premium IA |
| 132 | Ataway do Brasil Consultoria | 890 | 6 | 0.831 | 1 | 10 | 10 | 77 | 7 | 4.85 | Fora do ICP | Serviços | 201-500 | São Paulo | Empresa | Premium |
| 133 | Cloudster | 1298 | 7 | 0.5385 | 3 | 10 | 10 | 49 | 3 | 4.85 | Fora do ICP | Tecnologia / TI | 11-50 | Paraná | Empresa | ULTRA |
| 134 | Inov9 Consultoria Empresarial | 490.97 | 4 | 0.6818 | 2 | 10 | 10 | 79 | 7 | 4.85 | Fora do ICP | RH / Recrutamento | 51-200 | Minas Gerais | Consultoria | Premium |
| 135 | Vale Vitória | 1336.1 | 7 | 0.625 | 2 | 9.2 | 9 | 63 | 5 | 4.8 | Fora do ICP | Imobiliário | 51-200 | São Paulo | Empresa | ULTRA |
| 136 | Aspil Aspiração e Serviços Industriais LTDA | 1298 | 7 | 0.5 | 4 | 10 | 10 | 22 | 1 | 4.75 | Fora do ICP | Indústria / Manufatura | 201-500 | Bahia | Empresa | ULTRA |
| 137 | EDSON TERRA HUNTING & MENTORING | 967 | 6 | 0.6875 | 2 | 10 | 10 | 69 | 5 | 4.75 | Fora do ICP | RH / Recrutamento | 51-200 | Rio Grande do Sul | Consultoria | Premium IA |
| 138 | Grupo OK | 986.4 | 6 | 0.4722 | 4 | 1 | 1 | 70 | 7 | 4.7 | Fora do ICP | Serviços | 51-200 | Santa Catarina | Empresa | Premium IA |
| 139 | WK Technology | 1298 | 7 | 0.45 | 5 | 8.2 | 7 | 14 | 1 | 4.7 | Fora do ICP | Tecnologia / TI | 51-200 | Santa Catarina | Consultoria | ULTRA |
| 140 | Recrutamentos do Vale | 574.96 | 5 | 0.7391 | 1 | 10 | 10 | 70 | 7 | 4.65 | Fora do ICP | RH / Recrutamento | 1-10 | Santa Catarina | Consultoria | Premium |
| 141 | RB DESENVOLVIMENTO PROFISSIONAL  E GERENCIAL | 359.5 | 4 | 0.5192 | 3 | 9.4 | 9 | 60 | 5 | 4.6 | Fora do ICP | Consultoria Empresarial | Sem classificação | Pernambuco | Consultoria | Premium |
| 142 | NACIONAL TELHA INDUSTRIA E COMERCIO LTDA | 1166.66 | 7 | 0.7778 | 1 | 10 | 10 | 69 | 5 | 4.55 | Fora do ICP | Construção / Infraestrutura | Sem classificação | São Paulo | Empresa | ULTRA |
| 143 | Rihan Consultoria | 599 | 5 | 0.5 | 4 | 9.7 | 10 | 12 | 1 | 4.35 | Fora do ICP | Tecnologia / TI | 51-200 | Rio Grande do Sul | Consultoria | Premium |
| 144 | luzcon digital ltda | 870.3 | 6 | 0.7551 | 1 | 10 | 10 | 68 | 5 | 4.35 | Fora do ICP | Tecnologia / TI | 51-200 | São Paulo | Empresa | Premium IA |
| 145 | Reallizi | 450.12 | 4 | 0.5 | 4 | 9 | 9 | 39 | 2 | 4.25 | Fora do ICP | Serviços Financeiros | 51-200 | Rio de Janeiro | Empresa | Professional |
| 146 | Sicoob COOPMIL | 319.2 | 4 | 0.5 | 4 | 10 | 10 | 17 | 1 | 4.15 | Fora do ICP | Serviços Financeiros | 51-200 | São Paulo | Empresa | Premium |
| 147 | Regina Gregorio RH | 914.1 | 6 | 0.7143 | 1 | 10 | 10 | 58 | 4 | 4.1 | Fora do ICP | RH / Recrutamento | 1-10 | Rio Grande do Sul | Consultoria | Professional |
| 148 | A&L RH | 616 | 5 | 0.381 | 6 | 4 | 1 | 34 | 2 | 4.05 | Fora do ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Professional |
| 149 | Jannine Calixto Consultoria em RH | 643.6 | 5 | 0.6667 | 2 | 10 | 10 | 45 | 3 | 4.05 | Fora do ICP | RH / Recrutamento | 1-10 | Pernambuco | Consultoria | Professional |
| 150 | Jessica Barbiere | 1076.85 | 7 | 0.7727 | 1 | 10 | 10 | 45 | 3 | 4.05 | Fora do ICP | RH / Recrutamento | Sem classificação | São Paulo | Consultoria | Premium IA |
| 151 | K2 Solutions | 478.8 | 4 | 0.4583 | 4 | 9.4 | 9 | 14 | 1 | 4 | Fora do ICP | Tecnologia / TI | 11-50 | São Paulo | Consultoria | Premium |
| 152 | RAQUEL EVANGELISTA DA CRUZ BORGES | 740 | 5 | 0.8421 | 1 | 9 | 9 | 67 | 5 | 4 | Fora do ICP | RH / Recrutamento | 51-200 | Goiás | Consultoria | ULTRA |
| 153 | Evocont | 1000 | 7 | 0.9167 | 1 | 10 | 10 | 32 | 2 | 3.8 | Fora do ICP | Consultoria Empresarial | 11-50 | Paraná | Consultoria | Premium |
| 154 | THERA Consulting | 2727 | 9 | 0.8468 | 1 | 9.3 | 9 | 24 | 1 | 3.8 | Fora do ICP | Tecnologia / TI | 201-500 | São Paulo | Empresa | Premium IA |
| 155 | FADEL TRANSPORTES | 5137.7 | 10 | 1 | 1 | 8.6 | 7 | 14 | 1 | 3.7 | Fora do ICP | Transporte / Logística | 5.001-10.000 | São Paulo | Empresa | ULTRA |
| 156 | TOPTALENT | 440 | 4 | 0.8649 | 1 | 10 | 10 | 52 | 4 | 3.7 | Fora do ICP | RH / Recrutamento | 1-10 | Santa Catarina | Consultoria | Professional |
| 157 | EFEITO BORBOLETA DESENVOLVIMENTO HUMANO LTDA | 577 | 5 | 1 | 1 | 10 | 10 | 49 | 3 | 3.65 | Fora do ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Professional |
| 158 | Prolins It Solution | 399 | 4 | 0.6667 | 2 | 10 | 10 | 31 | 2 | 3.6 | Fora do ICP | Tecnologia / TI | 51-200 | Ceará | Empresa | Professional |
| 159 | Albany International | 329 | 4 | 0.5 | 4 | 7 | 5 | 28 | 1 | 3.4 | Fora do ICP | Indústria / Manufatura | 1.001-5.000 | Santa Catarina | Empresa | Start |
| 160 | Casagrande recrutamento | 539 | 5 | 0.8571 | 1 | 10 | 10 | 30 | 2 | 3.4 | Fora do ICP | RH / Recrutamento | 51-200 | Santa Catarina | Consultoria | Premium |
| 161 | Fênix Consultoria | 967 | 6 | 0.8 | 1 | 10 | 10 | 9 | 1 | 3.35 | Fora do ICP | Contabilidade | Sem classificação | Pernambuco | Empresa | Premium IA |
| 162 | Sensitera Gestão de Talentos | 899 | 6 | 0.7812 | 1 | 10 | 10 | 12 | 1 | 3.35 | Fora do ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Premium IA |
| 163 | Thompson Gestão de Pessoas | 860 | 6 | 0.7647 | 1 | 10 | 10 | 29 | 1 | 3.35 | Fora do ICP |  |  | Minas Gerais | Consultoria | ULTRA |
| 164 | INOVAR RH | 1653.75 | 8 | 1 | 1 | 8.9 | 7 | 16 | 1 | 3.3 | Fora do ICP | RH / Recrutamento | 51-200 | Amazonas | Consultoria | Premium IA |
| 165 | Grupo Pet Nobre | 577 | 5 | 0.9091 | 1 | 10 | 10 | 25 | 1 | 3.15 | Fora do ICP | Comércio / Varejo | 11-50 | Espírito Santo | Empresa | Premium IA |
| 166 | Priscila Rosa Desenvolvimento Humano | 616.9 | 5 | 1 | 1 | 10 | 10 | 24 | 1 | 3.15 | Fora do ICP | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Professional |
| 167 | DM Gestão de Pessoas | 219 | 3 | 0.7143 | 1 | 9 | 9 | 43 | 3 | 3.1 | Fora do ICP | RH / Recrutamento | Sem classificação | Pernambuco | Consultoria | Start |
| 168 | RH FAMA | 250 | 3 | 0.7143 | 1 | 10 | 10 | 30 | 2 | 3 | Fora do ICP | Tecnologia / TI | Sem classificação | Ceará | Empresa | Premium |
| 169 | Spin Inovações Imobiliárias | 509 | 5 | 0.75 | 1 | 9 | 9 | 26 | 1 | 3 | Fora do ICP | Imobiliário | 51-200 | Rio de Janeiro | Empresa | Premium |
| 170 | Supermercado Sertanejo Ltda | 549.15 | 5 | 1 | 1 | 9 | 9 | 22 | 1 | 3 | Fora do ICP | Hotelaria / Alimentação / Lazer | 51-200 | Santa Catarina | Empresa | Premium |
| 171 | DELLA E DELLE COSMETICOS | 399.05 | 4 | 1 | 1 | 10 | 10 | 14 | 1 | 2.95 | Fora do ICP | Serviços | 51-200 | Espírito Santo | Empresa | Premium |
| 172 | FUNDIÇÃO ARAGUAIA | 399 | 4 | 1 | 1 | 10 | 10 | 14 | 1 | 2.95 | Fora do ICP | Indústria / Manufatura | 201-500 | Minas Gerais | Empresa | Professional |
| 173 | Duo Consultoria | 618.05 | 5 | 0.6296 | 2 | 7.8 | 5 | 13 | 1 | 2.8 | Fora do ICP | RH / Recrutamento | 51-200 | Minas Gerais | Consultoria | Premium |
| 174 | Exito Recrutamentos e Seleção | 1477 | 7 | 1 | 1 | 7 | 5 | 21 | 1 | 2.8 | Fora do ICP | RH / Recrutamento | Sem classificação | Minas Gerais | Consultoria | ULTRA |
| 175 | Agl Consultoria e Treinamentos | 278.1 | 3 | 1 | 1 | 10 | 10 | 27 | 1 | 2.75 | Fora do ICP | Consultoria Empresarial | Sem classificação | Pernambuco | Consultoria | Professional |
| 176 | Instituto Alpha Lumen | 299 | 3 | 1 | 1 | 10 | 10 | 17 | 1 | 2.75 | Fora do ICP | Educação | 51-200 | São Paulo | ONG | Professional |
| 177 | RMC Mariano | 711 | 5 | 1 | 1 | 7 | 5 | 19 | 1 | 2.4 | Fora do ICP | Comércio / Varejo | 201-500 | Maranhão | Empresa | Premium |


## Aba: Análise ICP

| col1 | ANÁLISE DO PERFIL ICP — Clientes Ideais vs Base | col3 | col4 | col5 | col6 | col7 | col8 | col9 | LEGENDA — Como os Scores são calculados | col11 | col12 | col13 | col14 | col15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  | Pesos Atuais |  |  |  |  |  |
|  |  | ICP | Base Total |  |  |  |  |  | MRR (R$) | 20 |  |  |  |  |
|  | Nº Clientes | 38 | 252 |  |  |  |  |  | % Vagas Ruins | 40 |  |  |  |  |
|  | MRR Total | R$ 62.059,46 | R$ 282.067,51 |  |  |  |  |  | NPS | 15 |  |  |  |  |
|  | MRR Médio | R$ 1.633,14 | R$ 1.119,32 |  |  |  |  |  | Healthscore | 25 |  |  |  |  |
|  | NPS Médio | 9 | 9 |  |  |  |  |  | TOTAL | 100 |  |  |  |  |
|  | HS Médio | 81 | 57 |  |  |  |  |  |  |  |  |  |  |  |
|  | VR Médio | 16.6% | 43.9% |  |  |  |  |  | Classificação TIER |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  | ≥ 7.0 | ICP |  |  |  |  |
|  |  |  |  |  |  |  |  |  | 5.0 - 6.99 | Potencial |  |  |  |  |
|  | Conversão = % do segmento que virou ICP  \|  Índice > 1.0 = sobre-representado (verde) |  |  |  |  |  |  |  | < 5.0 | Fora do ICP |  |  |  |  |
|  | 1 — Por Setor |  |  |  |  |  |  |  | MRR (R$) |  | % Vagas Ruins |  | NPS |  |
|  | Setor | ICP | % ICPs | Base | % Base | Conversão | Índice |  | Faixa | Score | Faixa | Score | Faixa | Score |
|  | RH / Recrutamento | 10 | 0.2326 | 68 | 0.3285 | 0.1471 | 0.7079 |  | Sem MRR | 0 | ≤ 5% | 10 | ≥ 9 | 10 |
|  | Tecnologia / TI | 6 | 0.1395 | 33 | 0.1594 | 0.1818 | 0.8753 |  | < R$200 | 2 | 6-10% | 9 | 8-8.9 | 9 |
|  | Construção / Infraestrutura | 5 | 0.1163 | 9 | 0.0435 | 0.5556 | 2.6744 |  | R$200-399 | 4 | 11-15% | 8 | 7-7.9 | 7 |
|  | Transporte / Logística | 5 | 0.1163 | 10 | 0.0483 | 0.5 | 2.407 |  | R$400-599 | 5 | 16-20% | 7 | 5-6.9 | 5 |
|  | Indústria / Manufatura | 3 | 0.0698 | 16 | 0.0773 | 0.1875 | 0.9026 |  | R$600-799 | 6 | 21-25% | 6 | 3-4.9 | 3 |
|  | Consultoria Empresarial | 3 | 0.0698 | 12 | 0.058 | 0.25 | 1.2035 |  | R$800-999 | 7 | 26-30% | 5 | < 3 | 1 |
|  | Serviços Financeiros | 3 | 0.0698 | 7 | 0.0338 | 0.4286 | 2.0631 |  | R$1k-1.499 | 8 | 31-40% | 3 | Sem dados | 5 |
|  | Comércio / Varejo | 2 | 0.0465 | 16 | 0.0773 | 0.125 | 0.6017 |  | R$1.5k-1.999 | 9 | 41-50% | 2 |  |  |
|  | Jurídico | 2 | 0.0465 | 3 | 0.0145 | 0.6667 | 3.2093 |  | ≥ R$2.000 | 10 | > 50% | 1 |  |  |
|  | Terceiro Setor / ONGs | 1 | 0.0233 | 1 | 0.0048 | 1 | 4.814 |  |  |  | Sem dados | 5 |  |  |
|  | Hotelaria / Alimentação / Lazer | 1 | 0.0233 | 3 | 0.0145 | 0.3333 | 1.6047 |  |  |  |  |  |  |  |
|  | Saúde | 1 | 0.0233 | 7 | 0.0338 | 0.1429 | 0.6877 |  |  |  |  |  |  |  |
|  | Agro / Energia | 1 | 0.0233 | 7 | 0.0338 | 0.1429 | 0.6877 |  | Healthscore |  |  |  |  |  |
|  | Marketing / Publicidade | 0 | 0 | 3 | 0.0145 | 0 | 0 |  | Faixa | Score |  |  |  |  |
|  | Serviços | 0 | 0 | 1 | 0.0048 | 0 | 0 |  | ≥ 90 | 10 |  |  |  |  |
|  | Contabilidade | 0 | 0 | 3 | 0.0145 | 0 | 0 |  | 80-89 | 9 |  |  |  |  |
|  | Imobiliário | 0 | 0 | 3 | 0.0145 | 0 | 0 |  | 70-79 | 8 |  |  |  |  |
|  | Eventos | 0 | 0 | 2 | 0.0097 | 0 | 0 |  | 60-69 | 7 |  |  |  |  |
|  | Educação | 0 | 0 | 3 | 0.0145 | 0 | 0 |  | 50-59 | 6 |  |  |  |  |
|  | TOTAL | 43 | 1 | 207 | 1 | 0.2077 | 1 |  | 40-49 | 5 |  |  |  |  |
|  |  |  |  |  |  |  |  |  | 30-39 | 4 |  |  |  |  |
|  | 2 — Por Faixa de Colaboradores |  |  |  |  |  |  |  | 20-29 | 3 |  |  |  |  |
|  | Faixa Colaboradores | ICP | % ICPs | Base | % Base | Conversão | Índice |  | 10-19 | 2 |  |  |  |  |
|  | 51-200 | 21 | 0.4884 | 93 | 0.4493 | 0.2258 | 1.087 |  | < 10 | 1 |  |  |  |  |
|  | 201-500 | 7 | 0.1628 | 24 | 0.1159 | 0.2917 | 1.4041 |  | Sem dados | 5 |  |  |  |  |
|  | 501-1.000 | 6 | 0.1395 | 12 | 0.058 | 0.5 | 2.407 |  |  |  |  |  |  |  |
|  | 11-50 | 4 | 0.093 | 28 | 0.1353 | 0.1429 | 0.6877 |  |  |  |  |  |  |  |
|  | 5.001-10.000 | 2 | 0.0465 | 5 | 0.0242 | 0.4 | 1.9256 |  |  |  |  |  |  |  |
|  | 1.001-5.000 | 2 | 0.0465 | 9 | 0.0435 | 0.2222 | 1.0698 |  |  |  |  |  |  |  |
|  | Sem classificação | 1 | 0.0233 | 27 | 0.1304 | 0.037 | 0.1783 |  |  |  |  |  |  |  |
|  | 1-10 | 0 | 0 | 8 | 0.0386 | 0 | 0 |  |  |  |  |  |  |  |
|  | +10.000 | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | TOTAL | 43 | 1 | 207 | 1 | 0.2077 | 1 |  |  |  |  |  |  |  |
|  | 3 — Por Estado |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Estado | ICP | % ICPs | Base | % Base | Conversão | Índice |  |  |  |  |  |  |  |
|  | São Paulo | 20 | 0.4651 | 77 | 0.372 | 0.2597 | 1.2504 |  |  |  |  |  |  |  |
|  | Santa Catarina | 6 | 0.1395 | 24 | 0.1159 | 0.25 | 1.2035 |  |  |  |  |  |  |  |
|  | Minas Gerais | 5 | 0.1163 | 25 | 0.1208 | 0.2 | 0.9628 |  |  |  |  |  |  |  |
|  | Rio de Janeiro | 4 | 0.093 | 12 | 0.058 | 0.3333 | 1.6047 |  |  |  |  |  |  |  |
|  | Amazonas | 2 | 0.0465 | 4 | 0.0193 | 0.5 | 2.407 |  |  |  |  |  |  |  |
|  | Paraná | 2 | 0.0465 | 11 | 0.0531 | 0.1818 | 0.8753 |  |  |  |  |  |  |  |
|  | Tocantins | 1 | 0.0233 | 1 | 0.0048 | 1 | 4.814 |  |  |  |  |  |  |  |
|  | Rondônia | 1 | 0.0233 | 2 | 0.0097 | 0.5 | 2.407 |  |  |  |  |  |  |  |
|  | Goiás | 1 | 0.0233 | 5 | 0.0242 | 0.2 | 0.9628 |  |  |  |  |  |  |  |
|  | Pernambuco | 1 | 0.0233 | 11 | 0.0531 | 0.0909 | 0.4376 |  |  |  |  |  |  |  |
|  | Distrito Federal | 0 | 0 | 6 | 0.029 | 0 | 0 |  |  |  |  |  |  |  |
|  | Sergipe | 0 | 0 | 2 | 0.0097 | 0 | 0 |  |  |  |  |  |  |  |
|  | Rio Grande do Norte | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | Alto Paraná | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | Mato Grosso | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | Ceará | 0 | 0 | 2 | 0.0097 | 0 | 0 |  |  |  |  |  |  |  |
|  | Maranhão | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | Bahia | 0 | 0 | 4 | 0.0193 | 0 | 0 |  |  |  |  |  |  |  |
|  | Espírito Santo | 0 | 0 | 5 | 0.0242 | 0 | 0 |  |  |  |  |  |  |  |
|  | Amapá | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | Mato Grosso do Sul | 0 | 0 | 1 | 0.0048 | 0 | 0 |  |  |  |  |  |  |  |
|  | Rio Grande do Sul | 0 | 0 | 10 | 0.0483 | 0 | 0 |  |  |  |  |  |  |  |
|  | TOTAL | 43 | 1 | 207 | 1 | 0.2077 | 1 |  |  |  |  |  |  |  |
|  | 4 — Por Plano |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Plano | ICP | % ICPs | Base | % Base | Conversão | Índice |  |  |  |  |  |  |  |
|  | ULTRA | 17 | 0.3953 | 47 | 0.2271 | 0.3617 | 1.7412 |  |  |  |  |  |  |  |
|  | Premium IA | 14 | 0.3256 | 57 | 0.2754 | 0.2456 | 1.1824 |  |  |  |  |  |  |  |
|  | Professional | 8 | 0.186 | 49 | 0.2367 | 0.1633 | 0.786 |  |  |  |  |  |  |  |
|  | Premium | 3 | 0.0698 | 42 | 0.2029 | 0.0714 | 0.3439 |  |  |  |  |  |  |  |
|  | Recrutei Pass | 1 | 0.0233 | 8 | 0.0386 | 0.125 | 0.6017 |  |  |  |  |  |  |  |
|  | Start | 0 | 0 | 4 | 0.0193 | 0 | 0 |  |  |  |  |  |  |  |
|  | TOTAL | 43 | 1 | 207 | 1 | 0.2077 | 1 |  |  |  |  |  |  |  |
|  | 5 — Por Tipo de Empresa |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Tipo Empresa | ICP | % ICPs | Base | % Base | Conversão | Índice |  |  |  |  |  |  |  |
|  | Empresa | 29 | 0.6744 | 119 | 0.5749 | 0.2437 | 1.1731 |  |  |  |  |  |  |  |
|  | Consultoria | 10 | 0.2326 | 80 | 0.3865 | 0.125 | 0.6017 |  |  |  |  |  |  |  |
|  | Startup | 2 | 0.0465 | 4 | 0.0193 | 0.5 | 2.407 |  |  |  |  |  |  |  |
|  | Governo | 1 | 0.0233 | 1 | 0.0048 | 1 | 4.814 |  |  |  |  |  |  |  |
|  | ONG | 1 | 0.0233 | 3 | 0.0145 | 0.3333 | 1.6047 |  |  |  |  |  |  |  |
|  | TOTAL | 43 | 1 | 207 | 1 | 0.2077 | 1 |  |  |  |  |  |  |  |
|  | 6 — Lista Completa de Clientes ICP (ordenados por Score) |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Nº | Nome | SCORE | MRR (R$) | % Vagas Ruins | NPS | HS | Setor | Colaboradores | Estado | Tipo | Plano |  |  |
|  | 1 | Recovery | 9.35 | 2300 | 0.0667 | 10 | 85 | Serviços Financeiros | 201-500 | São Paulo | Empresa | ULTRA |  |  |
|  | 2 | Aena Brasil | 9.2 | 3120 | 0.1484 | 9.3 | 93 | Transporte / Logística | 5.001-10.000 | São Paulo | Empresa | Premium IA |  |  |
|  | 3 | DIPECARR | 9.15 | 1689.1 | 0.0625 | 10 | 81 | Comércio / Varejo | 201-500 | São Paulo | Empresa | Premium IA |  |  |
|  | 4 | PotencialRH | 8.85 | 1638.03 | 0.1285 | 8.5 | 97 | RH / Recrutamento | 11-50 | São Paulo | Consultoria | ULTRA |  |  |
|  | 5 | PROSUL | 8.7 | 1477 | 0.1 | 10 | 75 | Consultoria Empresarial | 501-1.000 | Santa Catarina | Empresa | ULTRA |  |  |
|  | 6 | FADEL TRANSPORTES | 8.65 | 5137.7 | 0.1808 | 8.9 | 97 | Transporte / Logística | 5.001-10.000 | São Paulo | Empresa | ULTRA |  |  |
|  | 7 | Global Service Engenharia LTDA | 8.65 | 967 | 0 | 10 | 61 | Construção / Infraestrutura | 51-200 | São Paulo | Empresa | Premium IA |  |  |
|  | 8 | INOVAR RH | 8.6 | 1653.75 | 0.1628 | 10 | 100 | RH / Recrutamento | 51-200 | Amazonas | Consultoria | Premium IA |  |  |
|  | 9 | Full Sales System | 8.6 | 1600 | 0.1575 | 10 | 99 | RH / Recrutamento | Sem classificação | Rio de Janeiro | Consultoria | ULTRA |  |  |
|  | 10 | Focus Tributos | 8.55 | 1819.8 | 0 | 10 |  | Consultoria Empresarial | 51-200 | São Paulo | Empresa | Premium IA |  |  |
|  | 11 | Fremix | 8.45 | 1061.5 | 0.0732 | 10 | 69 | Construção / Infraestrutura | 201-500 | São Paulo | Empresa | Premium IA |  |  |
|  | 12 | RH Renováveis | 8.4 | 2024.25 | 0.249 | 10 | 100 | RH / Recrutamento | 11-50 | São Paulo | Consultoria | Premium IA |  |  |
|  | 13 | SERBOM ARMAZENS GERAIS FRIGORIFICOS LTDA | 8.3 | 1096 | 0.1176 | 10 | 73 | Transporte / Logística | 501-1.000 | São Paulo | Empresa | Premium IA |  |  |
|  | 14 | Digisystem | 8.25 | 6498.1 | 0.2429 | 8.9 | 100 | Tecnologia / TI | 1.001-5.000 | São Paulo | Empresa | ULTRA |  |  |
|  | 15 | Singulari Consultoria | 8.2 | 708.6 | 0.0323 | 10 | 50 | Consultoria Empresarial | 11-50 | Amazonas | Empresa | Professional |  |  |
|  | 16 | Gestão e Propósito | 8 | 1305.57 | 0.2459 | 9.8 | 92 | RH / Recrutamento | 51-200 | São Paulo | Consultoria | ULTRA |  |  |
|  | 17 | Grupo Luta Pela Vida | 8 | 1038.4 | 0.2292 | 10 | 92 | Terceiro Setor / ONGs | 201-500 | Minas Gerais | ONG | ULTRA |  |  |
|  | 18 | Incorpore RH | 7.95 | 802 | 0.1667 | 9 | 88 | RH / Recrutamento | 51-200 | Minas Gerais | Consultoria | Professional |  |  |
|  | 19 | Paschoa Sociedade de Advogados | 7.85 | 967 | 0.1111 | 10 | 61 | Jurídico | 11-50 | São Paulo | Empresa | Premium IA |  |  |
|  | 20 | Pronutra do Brasil Comércio e Indústria Ltda | 7.85 | 1153.11 | 0 | 10 | 21 | Indústria / Manufatura | 51-200 | Santa Catarina | Empresa | Premium IA |  |  |
|  | 21 | Blips | 7.8 | 2373.9 | 0.18 | 6.7 | 87 | Serviços Financeiros | 51-200 | Minas Gerais | Startup | ULTRA |  |  |
|  | 22 | CRP TECH S.A | 7.8 | 850 | 0.2059 | 10 | 98 | Tecnologia / TI | 201-500 | Tocantins | Empresa | Professional |  |  |
|  | 23 | Azevedo Sette Advogados | 7.75 | 607.29 | 0.1562 | 10 | 83 | Jurídico | 501-1.000 | Minas Gerais | Empresa | Professional |  |  |
|  | 24 | Emiteaí Soluções em Tecnologia | 7.75 | 1345.9 | 0.1667 | 8.4 | 75 | Tecnologia / TI | 51-200 | Santa Catarina | Startup | Premium IA |  |  |
|  | 25 | Fluxxus Recursos Humanos | 7.75 | 399 | 0.1209 | 10 | 83 | RH / Recrutamento | 51-200 | Rondônia | Consultoria | Professional |  |  |
|  | 26 | IBR Engenharia | 7.75 | 1100 | 0.1774 | 8 | 76 | Construção / Infraestrutura | 51-200 | Santa Catarina | Empresa | ULTRA |  |  |
|  | 27 | MSS Transportes | 7.7 | 967 | 0.1667 | 10 | 71 | Transporte / Logística | 201-500 | Paraná | Empresa | Premium IA |  |  |
|  | 28 | Equipe Certa | 7.6 | 1450 | 0.2873 | 10 | 90 | RH / Recrutamento | 51-200 | Rio de Janeiro | Consultoria | Premium |  |  |
|  | 29 | Meso Carreira e Gestão LTDA | 7.6 | 1150 | 0.2634 | 10 | 100 | RH / Recrutamento | 51-200 | São Paulo | Consultoria | Recrutei Pass |  |  |
|  | 30 | Bidweb Security IT | 7.55 | 689 | 0.0769 | 10 | 48 | Tecnologia / TI | 51-200 | Pernambuco | Empresa | Premium |  |  |
|  | 31 | CONVERGÊNCIA TELEINFORMÁTICA LTDA | 7.55 | 577 | 0.1579 | 10 | 86 | Tecnologia / TI | 51-200 | São Paulo | Empresa | Professional |  |  |
|  | 32 | Maxxi | 7.5 | 908.6 | 0.2 | 7.5 | 80 | Tecnologia / TI | 51-200 | São Paulo | Empresa | ULTRA |  |  |
|  | 33 | Reallizi | 7.5 | 450.12 | 0 | 9 | 39 | Serviços Financeiros | 51-200 | Rio de Janeiro | Empresa | Professional |  |  |
|  | 34 | LOTERJ | 7.2 | 670.1 | 0 | 10 | 16 | Hotelaria / Alimentação / Lazer | 51-200 | Rio de Janeiro | Governo | Premium |  |  |
|  | 35 | Lello | 7.2 | 3496.17 | 0.3663 | 10 | 100 | Construção / Infraestrutura | 501-1.000 | São Paulo | Empresa | ULTRA |  |  |
|  | 36 | People Plan | 7.2 | 2137 | 0.3771 | 10 | 100 | RH / Recrutamento | 51-200 | Santa Catarina | Consultoria | Premium IA |  |  |
|  | 37 | Quantum Logistics | 7.2 | 743.5 | 0.2069 | 8.4 | 84 | Transporte / Logística | 51-200 | Santa Catarina | Empresa | ULTRA |  |  |
|  | 38 | TSE Engenharia e Automação | 7.2 | 3588 | 0.3636 | 10 | 91 | Indústria / Manufatura | 501-1.000 | Goiás | Empresa | ULTRA |  |  |
|  | 39 | QUIMASSA | 7.15 | 3110.64 | 0.24 | 9 |  | Construção / Infraestrutura | 501-1.000 | São Paulo | Empresa | ULTRA |  |  |
|  | 40 | Uniplastic | 7.15 | 1350 | 0.2 | 10 |  | Comércio / Varejo | 51-200 | São Paulo | Empresa | ULTRA |  |  |
|  | 41 | Consigaz | 7.05 | 2801.5 | 0.3223 | 8.8 | 100 | Agro / Energia | 1.001-5.000 | São Paulo | Empresa | ULTRA |  |  |
|  | 42 | Mouragro | 7 | 446.5 | 0.2651 | 10 | 98 | Saúde | 201-500 | Minas Gerais | Empresa | Premium IA |  |  |
|  | 43 | Peróxidos do Brasil | 7 | 724.05 | 0.1538 | 10 | 55 | Indústria / Manufatura | 51-200 | Paraná | Empresa | Professional |  |  |


## Aba: ICP Conjunta

| col1 | SEÇÃO 1 — Distribuição dos Tiers | col3 | col4 | col5 | col6 | col7 | col8 | col9 | col10 | col11 | col12 | col13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Tier | Qtd Clientes | % do Total | MRR Total | % MRR | MRR Médio |  |  |  |  |  |  |
|  | ICP | 59 | 0.2341 | 94045.45 | 0.3334 | 1593.9907 |  |  |  |  |  |  |
|  | Potencial | 71 | 0.2817 | 75026.64 | 0.266 | 1056.7132 |  |  |  |  |  |  |
|  | Fora do ICP | 47 | 0.1865 | 41482.16 | 0.1471 | 882.5991 |  |  |  |  |  |  |
|  | SEÇÃO 2 — Perfil dos Clientes ICP |  |  |  |  |  |  |  |  |  |  |  |
|  | 2A — Clientes ICP por Setor |  |  |  |  |  |  |  |  |  |  |  |
|  | Setor | Qtd ICP | % dos ICP | MRR Total ICP | MRR Médio |  |  |  |  |  |  |  |
|  | Agro / Energia | 4 | 0.0678 | 6615.71 | 1653.9275 |  |  |  |  |  |  |  |
|  | Comércio / Varejo | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Construção / Infraestrutura | 5 | 0.0847 | 12246.5 | 2449.3 |  |  |  |  |  |  |  |
|  | Consultoria Empresarial | 1 | 0.0169 | 459 | 459 |  |  |  |  |  |  |  |
|  | Contabilidade | 1 | 0.0169 | 1006.6 | 1006.6 |  |  |  |  |  |  |  |
|  | Educação | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Eventos | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Hotelaria / Alimentação / Lazer | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Imobiliário | 2 | 0.0339 | 5321.07 | 2660.535 |  |  |  |  |  |  |  |
|  | Indústria / Manufatura | 10 | 0.1695 | 14079.6 | 1407.96 |  |  |  |  |  |  |  |
|  | Jurídico | 2 | 0.0339 | 1574.29 | 787.145 |  |  |  |  |  |  |  |
|  | Marketing / Publicidade | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | RH / Recrutamento | 14 | 0.2373 | 17022.66 | 1215.9043 |  |  |  |  |  |  |  |
|  | Saúde | 3 | 0.0508 | 10106.83 | 3368.9433 |  |  |  |  |  |  |  |
|  | Serviços | 3 | 0.0508 | 1824.6 | 608.2 |  |  |  |  |  |  |  |
|  | Serviços Financeiros | 2 | 0.0339 | 5294.33 | 2647.165 |  |  |  |  |  |  |  |
|  | Tecnologia / TI | 9 | 0.1525 | 15346.36 | 1705.1511 |  |  |  |  |  |  |  |
|  | Terceiro Setor / ONGs | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Transporte / Logística | 2 | 0.0339 | 2441.9 | 1220.95 |  |  |  |  |  |  |  |
|  | 2B — Clientes ICP por Faixa de Colaboradores |  |  |  |  |  |  |  |  |  |  |  |
|  | Faixa | Qtd ICP | % dos ICP | MRR Total ICP | MRR Médio |  |  |  |  |  |  |  |
|  | 1-10 | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | 11-50 | 7 | 0.1186 | 8492.58 | 1213.2257 |  |  |  |  |  |  |  |
|  | 51-200 | 23 | 0.3898 | 26267.24 | 1142.0539 |  |  |  |  |  |  |  |
|  | 201-500 | 10 | 0.1695 | 12516.3 | 1251.63 |  |  |  |  |  |  |  |
|  | 501-1.000 | 6 | 0.1017 | 11576.16 | 1929.36 |  |  |  |  |  |  |  |
|  | 1.001-5.000 | 4 | 0.0678 | 15469.4 | 3867.35 |  |  |  |  |  |  |  |
|  | 5.001-10.000 | 2 | 0.0339 | 9402.27 | 4701.135 |  |  |  |  |  |  |  |
|  | +10.000 | 1 | 0.0169 | 3000 | 3000 |  |  |  |  |  |  |  |
|  | Sem classificação | 2 | 0.0339 | 1999 | 999.5 |  |  |  |  |  |  |  |
|  | 2C — Clientes ICP por Estado |  |  |  |  |  |  |  |  |  |  |  |
|  | Estado | Qtd ICP | % dos ICP | MRR Total ICP | MRR Médio |  |  |  |  |  |  |  |
|  | Alto Paraná | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Amapá | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Amazonas | 1 | 0.0169 | 708.6 | 708.6 |  |  |  |  |  |  |  |
|  | Bahia | 1 | 0.0169 | 992.97 | 992.97 |  |  |  |  |  |  |  |
|  | Ceará | 1 | 0.0169 | 577 | 577 |  |  |  |  |  |  |  |
|  | Distrito Federal | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Espírito Santo | 1 | 0.0169 | 399 | 399 |  |  |  |  |  |  |  |
|  | Goiás | 2 | 0.0339 | 5265.7 | 2632.85 |  |  |  |  |  |  |  |
|  | Maranhão | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Mato Grosso | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Mato Grosso do Sul | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Minas Gerais | 8 | 0.1356 | 11903.76 | 1487.97 |  |  |  |  |  |  |  |
|  | Paraná | 1 | 0.0169 | 724.05 | 724.05 |  |  |  |  |  |  |  |
|  | Paraíba | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Pernambuco | 2 | 0.0339 | 1309.9 | 654.95 |  |  |  |  |  |  |  |
|  | Rio Grande do Norte | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Rio Grande do Sul | 1 | 0.0169 | 539 | 539 |  |  |  |  |  |  |  |
|  | Rio de Janeiro | 4 | 0.0678 | 5712.75 | 1428.1875 |  |  |  |  |  |  |  |
|  | Rondônia | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Roraima | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | Santa Catarina | 8 | 0.1356 | 12929.99 | 1616.2487 |  |  |  |  |  |  |  |
|  | Sergipe | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | São Paulo | 28 | 0.4746 | 52132.73 | 1861.8832 |  |  |  |  |  |  |  |
|  | Tocantins | 1 | 0.0169 | 850 | 850 |  |  |  |  |  |  |  |
|  | 2D — Clientes ICP por Tipo de Empresa |  |  |  |  |  |  |  |  |  |  |  |
|  | Tipo | Qtd ICP | % dos ICP | MRR Total ICP | MRR Médio |  |  |  |  |  |  |  |
|  | Consultoria | 16 | 0.2712 | 18187.66 | 1136.7287 |  |  |  |  |  |  |  |
|  | Empresa | 40 | 0.678 | 70685.12 | 1767.128 |  |  |  |  |  |  |  |
|  | Governo | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | ONG | 1 | 0.0169 | 934.56 | 934.56 |  |  |  |  |  |  |  |
|  | Startup | 2 | 0.0339 | 4238.11 | 2119.055 |  |  |  |  |  |  |  |
|  | 2E — Clientes ICP por Plano |  |  |  |  |  |  |  |  |  |  |  |
|  | Plano | Qtd ICP | % dos ICP | MRR Total ICP | MRR Médio |  |  |  |  |  |  |  |
|  | Premium | 6 | 0.1017 | 4286 | 714.3333 |  |  |  |  |  |  |  |
|  | Premium IA | 18 | 0.3051 | 30686.22 | 1704.79 |  |  |  |  |  |  |  |
|  | Professional | 12 | 0.2034 | 9028.51 | 752.3758 |  |  |  |  |  |  |  |
|  | Recrutei Pass | 3 | 0.0508 | 5952.75 | 1984.25 |  |  |  |  |  |  |  |
|  | Start | 0 | 0 | 0 | 0 |  |  |  |  |  |  |  |
|  | ULTRA | 20 | 0.339 | 44091.97 | 2204.5985 |  |  |  |  |  |  |  |
|  | SEÇÃO 3 — Métricas Médias por Tier |  |  |  |  |  |  |  |  |  |  |  |
|  | Métrica | Média ICP | Média Potencial | Média Fora do ICP | Delta ICP vs Fora |  |  |  |  |  |  |  |
|  | MRR (R$) | 1593.9907 | 1056.7132 | 882.5991 | 711.3915 |  |  |  |  |  |  |  |
|  | NPS Médio | 9.2983 | 8.5479 | 9.1702 | 0.1281 |  |  |  |  |  |  |  |
|  | Healthscore | 79.2712 | 59.0282 | 35.6596 | 43.6116 |  |  |  |  |  |  |  |
|  | Candidatos/Vaga (REMOVIDO) | 92.0039 | 96.1867 | 72.4667 | 19.5373 |  |  |  |  |  |  |  |
|  | % Vagas Ruins | 0.4008 | 0.4428 | 0.4236 | -0.0229 |  |  |  |  |  |  |  |
|  | SEÇÃO 4 — Resumo ICP Conjunta |  |  |  |  |  |  |  |  |  |  |  |
|  | Dimensão | Segmento Predominante | Qtd ICP | % dos ICP |  |  |  |  |  |  |  |  |
|  | Setor | RH / Recrutamento | 14 | 0.2373 |  |  |  |  |  |  |  |  |
|  | Faixa Colab. | 51-200 | 23 | 0.3898 |  |  |  |  |  |  |  |  |
|  | Estado | São Paulo | 28 | 0.4746 |  |  |  |  |  |  |  |  |
|  | Tipo Empresa | Empresa | 40 | 0.678 |  |  |  |  |  |  |  |  |
|  | Plano | ULTRA | 20 | 0.339 |  |  |  |  |  |  |  |  |
|  | ICP da Recrutei (visão conjunta): Empresa do setor de RH / Recrutamento, com 51-200 colaboradores, em São Paulo, plano ULTRA. Baseado em 59 clientes reais com score >= 7.0. MRR médio do ICP: R$1593,991. NPS médio: 9,3. Candidatos/vaga médio: 92,0. |  |  |  |  |  |  |  |  |  |  |  |
|  | SEÇÃO 5 — Anti-ICP Conjunta |  |  |  |  |  |  |  |  |  |  |  |
|  | Dimensão | Segmento Predominante | Qtd Fora | % dos Fora |  |  |  |  |  |  |  |  |
|  | Setor | RH / Recrutamento | 17 | 0.3617 |  |  |  |  |  |  |  |  |
|  | Faixa Colab. | 51-200 | 23 | 0.4894 |  |  |  |  |  |  |  |  |
|  | Estado | São Paulo | 14 | 0.2979 |  |  |  |  |  |  |  |  |
|  | Tipo Empresa | Consultoria | 24 | 0.5106 |  |  |  |  |  |  |  |  |
|  | Plano | Premium IA | 10 | 0.2128 |  |  |  |  |  |  |  |  |
|  | Estes perfis concentram os clientes com pior performance. Devem ser desqualificados ou tratados como oportunistas. |  |  |  |  |  |  |  |  |  |  |  |
|  | SEÇÃO 6 — Comparativo Isolada vs Conjunta |  |  |  |  |  |  |  |  |  |  |  |
|  | Dimensão | Vencedor Isolada | Vencedor Conjunta | São iguais? |  |  |  |  |  |  |  |  |
|  | Setor | Jurídico | RH / Recrutamento | DIVERGE |  |  |  |  |  |  |  |  |
|  | Faixa Colab. | 201-500 funcionários | 51-200 | DIVERGE |  |  |  |  |  |  |  |  |
|  | Estado | São Paulo | São Paulo | Sim |  |  |  |  |  |  |  |  |
|  | Tipo Empresa | Empresa | Empresa | Sim |  |  |  |  |  |  |  |  |
|  | Plano | ULTRA | ULTRA | Sim |  |  |  |  |  |  |  |  |
|  | A visão isolada ranqueia segmentos por scoring ponderado. A visão conjunta identifica o padrão real dos melhores clientes. Quando divergem, priorize a visão conjunta — ela reflete a realidade da base. |  |  |  |  |  |  |  |  |  |  |  |
|  | SEÇÃO 7 — Top 10 Clientes ICP |  |  |  |  |  |  |  |  |  |  |  |
|  | Rank | Nome | MRR | Setor | Faixa Colab | Estado | Plano | Tipo | NPS | HS | Cand/Vaga | Score |
|  | 1 | Aena Brasil | 967 | 10 | 9.85 | ICP | 5.001-10.000 | Construção / Infraestrutura | 5 | 24 | 152.3 | 9 |
|  | 2 | DIPECARR | 419.3 | 9 | 1900-01-09 08:24:00 | ICP | 201-500 | Indústria / Manufatura | 10 | 14 |  | 10 |
|  | 3 | Hubert Imóveis e Administracão LTDA | 776.6 | 9 | 9.35 | ICP |  | Imobiliário | 10 |  |  | 10 |
|  | 4 | Recovery | 1677.9 | 9 | 9.15 | ICP | 201-500 | Serviços Financeiros | 9.5 | 14 | 50.5 | 10 |
|  | 5 | Gestão e Propósito | 1819.8 | 10 | 9 | ICP | 51-200 | RH / Recrutamento | 10 |  | 489.7 | 10 |
|  | 6 | Engelmig Energia | 1305.57 | 10 | 8.95 | ICP |  | Agro / Energia | 9.8 | 92 | 115 | 7 |
|  | 7 | TSE Engenharia e Automação | 967 | 10 | 8.85 | ICP | 501-1.000 | Construção / Infraestrutura | 10 | 69 | 26.9 | 5 |
|  | 8 | Digisystem | 7000 | 10 | 8.75 | ICP | 1.001-5.000 | Tecnologia / TI | 5.4 | 100 | 58.4 | 7 |
|  | 9 | Itacorda Industria e Comercio de  Cordas Ltda | 2402.12 | 9 | 8.6 | ICP | 201-500 | Indústria / Manufatura | 10 | 85 | 198.3 | 9 |
|  | 10 | SERBOM ARMAZENS GERAIS FRIGORIFICOS LTDA | 724.05 | 7 | 8.5 | ICP | 501-1.000 | Transporte / Logística | 10 | 55 | 87.3 | 9 |
