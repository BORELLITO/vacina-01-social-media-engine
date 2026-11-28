# VACINA 01 — Camada de Direção de Arte V1
Status: INTEGRADA COMO ESPECIFICAÇÃO OPERACIONAL
Data: 28/11/2026
## Objetivo
Adicionar ao motor VACINA 01 vocabulário profissional de direção de arte, tipografia, hierarquia, composição, espaço, responsividade e revisão visual em navegador, sem substituir o Rosé Editorial, a validação clínica, a aprovação humana ou os gates existentes.
## Fontes externas fixadas
### Hallmark
- Repositório: https://github.com/Nutlope/hallmark
- Commit fixado: 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
- Licença verificada: MIT
- Uso no VACINA: direção de composição, escolha de material, anti-padrões de aparência genérica, redesign/audit e revisão em navegador.
- Capacidades relevantes: temas, hero-first, floor/reflex/finish gates, screenshots e sloplint.
- Instalação upstream para Codex: npx skills add nutlope/hallmark -g --agent codex
### Impeccable
- Repositório: https://github.com/pbakaus/impeccable
- Commit fixado: 2fc5e1459efbbf06d92c7306517c286bf12490cf
- Licença verificada: Apache-2.0
- Uso no VACINA: crítica, typesetting, layout, polish, audit, harden e detector mecânico de anti-padrões.
- Capacidades relevantes: critique, audit, typeset, layout, polish, live review e detector sem API de IA.
- Instalação upstream para Codex: npx impeccable install --providers=codex --scope=project
### Taste Skill
- Repositório: https://github.com/Leonxlnx/taste-skill
- Skill: design-taste-frontend
- Commit fixado: 952435f63acece7d2fcb4b4d3c1786c1c43603e0
- Licença verificada: MIT
- Uso no VACINA: sistema visual, escala tipográfica, layout, consistência, acabamento e gate em navegador real.
- Capacidades relevantes: tokens, type pairing, layout deal, consistency, responsive checks, screenshots e finish gate.
- Instalação upstream para Codex: npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend
## Adaptação para artes sociais
Essas skills foram criadas principalmente para interfaces web. No VACINA, elas entram como camada de direção de arte para posts, carrosséis e Reels por meio de um artboard HTML fiel à peça ou ao frame. O fluxo correto é:
1. ORQ-00 lê brand_lock, decisões, cockpit, engine lock e QA gate.
2. O agente de direção seleciona somente as skills necessárias.
3. A peça é representada em artboard HTML com o formato real, por exemplo 1080x1350 para carrossel ou 1080x1920 para Reel.
4. Hallmark orienta a ideia visual e remove defaults genéricos.
5. Impeccable faz critique, typeset, layout e audit.
6. Taste verifica consistência, alinhamento, responsividade e acabamento em Chrome/Chromium.
7. ART-05 adapta tudo ao Rosé Editorial aprovado.
8. QA-09 revisa o PNG/JPG/MP4 real, a miniatura, a proveniência e os gates.
9. Larissa valida qualquer conteúdo clínico.
10. Borelli aprova a versão exata antes da publicação.
## Precedência obrigatória
1. Decisão humana específica da peça.
2. config/brand_lock.json.
3. ENGINE_LOCK_V1_1.md e QA_GATE_V1_1.md.
4. Validação clínica da Dra. Larissa.
5. Esta camada de direção de arte.
6. Defaults das skills externas.
Nenhuma skill pode introduzir verde, excesso de rosé, logo inventado, imagem não autorizada, promessa clínica, depoimento fictício, preço inventado, publicação ou gasto.
## O que o navegador valida
- proporção e área segura do artboard;
- hierarquia, escala e colisão tipográfica;
- alinhamentos, espaçamento e consistência entre telas;
- contraste e legibilidade em tamanhos equivalentes;
- comportamento responsivo do artboard;
- presença de elementos reais, sem placeholders ou conteúdo inventado;
- captura em tela cheia e miniatura.
O navegador não prova beleza, aprovação humana, adequação clínica, consentimento de imagem ou autorização de publicação. A inspeção do arquivo raster final continua obrigatória.
## Comandos de referência
/hallmark audit <artboard> ou $hallmark <brief> para direção e anti-slop.
$impeccable critique <alvo>, $impeccable typeset <alvo>, $impeccable layout <alvo>, $impeccable audit <artboard> e $impeccable polish <alvo>.
node scripts/consistency.mjs <url-ou-arquivo> --page service, node assets/layout/check.mjs <url-ou-arquivo> e node scripts/gate.mjs para o Taste Skill, quando o clone estiver instalado localmente.
## Limites de integração
- Este arquivo fixa os repositórios e os commits; não copia cegamente todo o código upstream para o repositório do VACINA.
- Instalação local das skills e Chrome/Chromium precisam ser comprovados no ambiente que executar o artboard.
- Sem runtime compatível, o agente deve declarar SKILL_NAO_EXECUTADA e usar somente a análise identificada como análise do assistente.
- A camada não transforma arquivos de imagem em site nem promete que um detector web validou o PNG final.
- A aprovação visual da capa V6 continua independente e ligada ao arquivo exato.
## Critério de aceite
A integração só pode ser considerada operacional quando houver: (a) instalação verificável ou cópia versionada das três skills; (b) artboard do próximo job; (c) captura em navegador nas larguras previstas; (d) relatório de Hallmark/Impeccable/Taste; (e) QA-09 sem bloqueio; (f) validação clínica quando aplicável; e (g) aprovação humana da versão exata.
