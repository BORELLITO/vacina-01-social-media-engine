# VACINA 01 — Módulos de Inteligência Editorial V1

Status: IMPLEMENTAÇÃO EM BRANCH ISOLADA
Branch: feat/editorial-intelligence-modules-v1
Projeto: Dra. Larissa Pavan Benato | Vacinação Domiciliar

## Objetivo

Adaptar três estruturas úteis observadas em prompts públicos para o motor VACINA 01:

1. descoberta de pautas;
2. arquitetura de carrosséis;
3. arquitetura de Reels.

A adaptação não copia os prompts como regra universal. Ela os subordina ao ORQ-00, ao brand lock, aos gates clínicos, ao QA e à aprovação humana.

## O que foi corrigido

- volume fixo de ideias substituído por priorização baseada em evidência;
- fatos exigem fonte e data de observação;
- fatos, hipóteses e alegações clínicas são separados;
- carrosséis aceitam de 3 a 8 slides, conforme a ideia;
- GANCHO, PROBLEMA, DESENVOLVIMENTO e CTA tornam-se funções, não um molde visual rígido;
- cada bloco visual precisa explicar, reforçar ou contextualizar o texto;
- fundos decorativos ou semanticamente desconectados são bloqueados;
- Reels aceitam até três hooks por padrão, sem promessa de viralização;
- CTA por palavra-chave exige automação comprovada;
- CTA respeita o objetivo da peça, podendo priorizar salvar, compartilhar, conversar ou agendar;
- validação técnica não é confundida com validação clínica, aprovação estética ou publicação.

## Arquitetura

- config/editorial_intelligence.json: contrato e defaults;
- runtime/editorial_contract.py: validador determinístico, sem rede e sem LLM;
- tests/test_editorial_contract.py: testes de regressão;
- docs/EDITORIAL_INTELLIGENCE_MODULE_V1.md: documentação da integração.

O módulo é complementar. Não cria um segundo motor, não ativa agentes autônomos e não altera publicação, agendamento ou contatos externos.

## Fluxo

PAUTA/EVIDÊNCIA → BRIEFING → MÓDULO EDITORIAL → QA TÉCNICO → VALIDAÇÃO CLÍNICA QUANDO APLICÁVEL → APROVAÇÃO HUMANA → PUBLICAÇÃO AUTORIZADA

## Critérios de aceite

- brief válido retorna PASS;
- brief incompleto retorna BLOCKED;
- alegação clínica sem validação da Dra. Larissa retorna BLOCKED;
- CTA de palavra-chave sem automação real retorna BLOCKED;
- carrossel de quatro slides é válido;
- fundo sem relação semântica retorna BLOCKED;
- Reel sem promessa de viralização pode passar na camada técnica;
- publish, schedule e external_contact verdadeiros são bloqueados;
- publishable só pode ser verdadeiro com aprovação humana explícita.

## Limitações

O módulo não comprova:

- verdade clínica;
- beleza ou qualidade estética do raster final;
- consentimento ou direitos de imagem;
- execução de Hallmark, Impeccable, Taste ou browser QA;
- sincronização com Library, Drive ou Sheets;
- publicação ou agendamento.

Esses estados continuam exigindo evidência específica e registro no motor.
