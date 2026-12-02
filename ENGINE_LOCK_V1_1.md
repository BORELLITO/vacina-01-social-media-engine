# VACINA 01 — ENGINE LOCK V1.1

Data de sincronização: 16/11/2026
Repositório canônico: BORELLITO/vacina-01-social-media-engine
Motor principal: CURRENT_ENGINE.md — V4.1
Corpo principal: PROMPT_MESTRE_SOCIAL_MEDIA.md — V4
Cockpit operacional: START_COCKPIT_CURRENT_V4_1.md
Especificação visual: DESIGN_SYSTEM_STATUS_V0_1.md
Estado do repositório: IMPLEMENTADO — V4.1 sincronizado na branch main

## Fonte de verdade

Este repositório é a fonte técnica do motor operacional. A Library e o Google Sheets continuam como registros operacionais e evidências do projeto. Nenhuma arte deve ser criada usando cópia antiga, memória isolada ou script não reconciliado com este repositório.

## Pré-voo obrigatório

1. Ler CURRENT_ENGINE.md.
2. Ler o Prompt Mestre e o Adendo V4.1.
3. Ler o cockpit vigente.
4. Ler a especificação visual vigente e conferir se os tokens necessários estão validados.
5. Conferir identidade visual, assets aprovados, bloqueios e reprovações.
6. Conferir os estados independentes de arte, copy, clínica e publicação.
7. Se o repositório não puder ser lido ou houver conflito não resolvido, BLOQUEAR a produção.
8. Após produzir, executar os gates de QA e registrar a versão exata.
9. Nunca chamar candidata de aprovada sem evidência humana vinculada ao arquivo exato.

## Travas visuais vigentes

- Direção: Rosé Editorial.
- Paleta-base: branco, marfim, rosa antigo/rosé, coral suave, taupe, marrom/grafite.
- Verde e verde-oliva: PROIBIDOS na arte P04 e nas próximas peças, salvo decisão humana explícita que substitua esta regra.
- Foto da Larissa: não obrigatória. Quando usada, preservar suas características originais.
- Hook: maior destaque tipográfico da peça.
- Feed: clean, editorial, acolhedor, profissional e sem aparência genérica de IA.
- Master preferencial: 2160×2700 px, proporção 4:5.
- Não enviar binários pesados ao GitHub por padrão; usar Library/Drive para artes e GitHub para motor, manifests e controle.

## Leitura do GitHub

Na auditoria de 02/12/2026, a leitura do repositório e da branch de trabalho foi comprovada por rota técnica. Esta é uma nota de auditoria, não um recibo permanente: cada execução deve confirmar branch, commit e arquivos atuais. Se a leitura técnica falhar em uma execução futura, bloquear aquela execução e registrar o erro. A leitura do GitHub não prova instalação das skills, sincronização externa, aprovação clínica, aprovação estética ou publicação.

## Estados independentes

Arte, copy, clínica, arquivo e publicação devem possuir estados próprios. Uma aprovação estética não aprova clínica; uma validação clínica não confirma publicação; um teste técnico não prova aprovação estética.

## Incidente que originou esta trava

Em versões anteriores do P04, a produção foi feita a partir de cockpit/Library e script local sem uma verificação obrigatória contra um repositório GitHub canônico. Isso permitiu deriva visual e a introdução de verde/oliva, posteriormente corrigida na V6. A causa foi falha de governança, não uma aprovação nova.

## Regra de rollback

Nunca sobrescrever binário aprovado ou histórico. Criar nova versão, manter a anterior intacta e registrar motivo, hash, estado anterior, estado atual e risco residual.
