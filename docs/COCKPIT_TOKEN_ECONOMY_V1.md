# VACINA 01 — Cockpit e economia de contexto V1

Status: IMPLEMENTADO EM BRANCH ISOLADA
Branch: feat/editorial-intelligence-modules-v1

## O que foi integrado

- config/token_economy.json define perfis e limites suaves de contexto;
- runtime/project_cockpit.py gera um recibo compacto com arquivos selecionados, bytes e SHA-256;
- AGENTS.md torna o cockpit o primeiro passo operacional;
- src/orq.py aceita --editorial-brief e conecta o contrato editorial ao gate existente;
- runtime/editorial_contract.py carrega as regras editoriais do JSON, reduzindo duplicação e deriva;
- testes cobrem o cockpit e a ponte editorial.

## Comandos

python runtime/project_cockpit.py --mode STATUS
python runtime/project_cockpit.py --mode PRODUCAO --out reports/PROJECT_COCKPIT.json
python src/orq.py validate jobs/<job>.json BRIEFING --editorial-brief <brief>.json

## Política

1. Começar pelo menor perfil suficiente.
2. Reutilizar hashes e recibos no mesmo fluxo.
3. Expandir somente por bloqueio, conflito ou dependência nomeada.
4. Não enviar binários se o hash e o manifesto forem suficientes.
5. Nunca remover validação clínica, visual ou de autorização para economizar contexto.
6. Estimativa de tokens é aproximação de tamanho de contexto, não medição de cobrança do modelo.

## O que permanece fora do escopo

- não mede a cobrança real de tokens do provedor;
- não sincroniza Library, Drive ou Sheets automaticamente;
- não executa subagentes LLM em background;
- não publica, agenda, envia mensagens ou faz merge;
- não substitui aprovação humana, validação clínica ou revisão estética.

## Critério de aceite

A integração só deve ser promovida quando o CI confirmar a suíte existente e os novos testes. A aprovação dos checks continua sendo técnica; o merge e a operação editorial continuam sujeitos à governança humana.
