# Auditoria rigorosa — 02/12/2026

## Resultado executivo

Foi identificada e corrigida uma lacuna de continuidade: o motor tinha perfis de agentes e documentos de decisão, mas não tinha um protocolo versionado para selecionar contexto mínimo, registrar a verdade sobre sincronizações externas e auditar deriva entre cópias duplicadas.

## Evidências verificadas

- Repositório público: `BORELLITO/vacina-01-social-media-engine`.
- A branch de direção de arte estava 8 commits à frente e 0 atrás de `main` no momento da auditoria.
- A suíte existente executou 63 testes: 60 passaram e 3 foram pulados por ausência de mídia real local. Não houve falha existente nessa execução.
- As cópias duplicadas de configuração e runtime estavam byte a byte idênticas antes desta alteração; agora existe um gate para impedir deriva futura.
- As três skills estão pinadas por repositório, commit e licença no `config/design_skills.json`, mas a instalação/execução real e a checagem visual em navegador continuam não executadas nesta integração.

## Achados e correções

| ID | Achado | Correção |
| --- | --- | --- |
| GOV-001 | Skills pinadas não provam instalação nem execução. | Mantido o status conservador e incluída lista explícita de alegações não feitas. |
| GOV-002 | Não havia protocolo de memória/write-back. | Criado `config/memory_protocol.json` com fontes, precedência, gatilhos, conflitos e recibos obrigatórios. |
| GOV-003 | Não havia seleção de contexto por tarefa. | Criado `config/context_profiles.json` e `runtime/context_manifest.py`. |
| GOV-004 | `ENGINE_LOCK_V1_1.md` tinha uma afirmação histórica de 404 incompatível com a leitura atual. | Substituída por nota auditável e condicional. |
| GOV-005 | Cópias paralelas poderiam divergir sem aviso. | Criado `scripts/governance_audit.py` e teste automatizado de hashes. |
| GOV-006 | Não havia gate CI para governança e economia de contexto. | Criado workflow dedicado. |

## O que permanece pendente

- Executar de fato Hallmark, Impeccable, Taste e QA de navegador em ambiente compatível; o repositório não simula essa prova.
- Validar códigos hex, fontes definitivas e referência isolada do logo.
- Reconciliar o estado operacional de Library/Sheets com recibo atual; o repositório declara essa conexão como não ligada.
- Validar clínica com Larissa, aprovação humana final e eventual publicação.
- Gerar/publicar o Reel 2.5D; os documentos atuais são direção e piloto, não mídia final.

## Critério de continuidade

Qualquer mudança futura deve passar pelo audit de governança, manifest de contexto correspondente e testes. A promoção da branch de direção de arte para `main` só deve ocorrer depois da revisão humana e da prova real das dependências que continuam pendentes.
