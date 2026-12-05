# Catálogo de Integrações — VACINA 01

**Projeto:** Dra. Larissa Pavan Benato | Vacinação Domiciliar  
**Repositório:** BORELLITO/vacina-01-social-media-engine  
**Branch de trabalho:** audit/governance-memory-v1  
**Data da auditoria:** 2026-12-05  
**Status:** proposta versionada; nenhuma integração externa instalada ou autorizada para publicação.

## Objetivo

Avaliar skills, conectores e projetos públicos do GitHub para aumentar a confiabilidade do motor editorial, da direção visual, do QA e da preparação de Reels, sem substituir os gates humanos, clínicos e de marca.

Estrelas do GitHub são apenas um sinal de adoção. A decisão considera também licença, manutenção, segurança, compatibilidade, custo, dependências, permissões e utilidade específica para o VACINA 01.

## Decisão executiva

### Adotar como base técnica

| Componente | Repositório | Uso planejado | Licença | Gate |
|---|---|---|---|---|
| Playwright | https://github.com/microsoft/playwright | Testar dashboards, previews, formulários e fluxos sem publicação | Apache-2.0 | Não acessar conta real por padrão |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | Validar e preparar vídeo, áudio, proporção, legendas e metadados | LGPL/GPL conforme componentes | Gerar artefatos locais; revisão humana obrigatória |

### Aproveitar como referência, sem importar automaticamente

| Componente | Repositório | Utilidade | Decisão |
|---|---|---|---|
| Superpowers | https://github.com/obra/superpowers | TDD, evidência, revisão e redução de improviso | Adaptar princípios ao motor, sem copiar o framework inteiro |
| axe-core | https://github.com/dequelabs/axe-core | Acessibilidade de interfaces web internas | Opcional; não substitui QA visual de artes |
| Browser Use | https://github.com/browser-use/browser-use | Exploração de QA em navegador | Laboratório isolado; proibido para publicação ou mensagens |

### Avaliar somente após pré-condições

| Componente | Repositório | Benefício possível | Bloqueio atual |
|---|---|---|---|
| MCP Registry | https://github.com/modelcontextprotocol/registry | Descobrir servidores MCP versionados | Catálogo em evolução; servidor só entra após auditoria individual |
| Composio | https://github.com/ComposioHQ/composio | Camada de toolkits e autenticação | Pode duplicar conectores já disponíveis e ampliar superfície de credenciais |
| Mixpost | https://github.com/inovector/mixpost | Calendário e rascunhos de conteúdo social | Exige avaliação da API Meta, conta profissional e fluxo de aprovação |
| Remotion | https://github.com/remotion-dev/remotion | Composição programática de Reels | Licença especial; só avaliar após confirmar elegibilidade comercial |

### Não integrar neste momento

| Componente | Motivo |
|---|---|
| n8n | Projeto suspenso para este escopo e licença fair-code/source-available, não uma licença open source tradicional |
| vercel-labs/agent-skills | O README declara MIT, mas não há evidência suficiente de um arquivo LICENSE formal no repositório; manter em observação |
| Qualquer publicador não oficial de Instagram | Risco de conta, permissões, conformidade e publicação sem aprovação |

## Ordem técnica aprovada para avaliação

1. Criar gate determinístico de QA com Playwright para páginas e previews locais.
2. Criar validação de mídia com FFmpeg: resolução, proporção, duração, codec, áudio, legendas e integridade do arquivo.
3. Registrar receipts de teste no artefato de cada peça.
4. Manter `publish=false`, `schedule=false` e `external_contact=false` como padrões.
5. Só estudar Mixpost/API Meta depois de validar o fluxo editorial e obter autorização específica.

## Regras de segurança e governança

- Nenhum token, senha, cookie, ID privado ou credencial pode entrar no GitHub.
- Nenhuma integração recebe permissão de publicação por padrão.
- Nenhum conteúdo clínico é aprovado por teste técnico.
- Nenhuma imagem, depoimento, paciente, CRMV, preço ou resultado pode ser inventado.
- Conteúdo clínico continua dependente da validação da Dra. Larissa.
- A aprovação estética final continua dependente de Borelli.
- Publicação, agendamento, contato externo, gastos e alterações sensíveis permanecem bloqueados sem autorização própria.
- Skills declarativas não são tratadas como agentes executados sem receipt real.
- Browser QA só pode ser declarado quando houver evidência rastreável do teste.

## Critérios mínimos para uma futura integração

Uma integração só pode mudar de `avaliar` para `adotar` quando houver:

- licença identificada e compatível;
- repositório ativo ou manutenção justificável;
- dependências e permissões mapeadas;
- teste isolado reproduzível;
- rollback simples;
- ausência de regressão no brand lock e nos gates;
- nenhuma publicação ou contato externo no teste;
- receipt com data, versão, comando/fluxo e resultado.

## Fontes consultadas

- MCP Servers: https://github.com/modelcontextprotocol/servers
- MCP Registry: https://github.com/modelcontextprotocol/registry
- Playwright: https://github.com/microsoft/playwright
- FFmpeg: https://github.com/FFmpeg/FFmpeg
- Superpowers: https://github.com/obra/superpowers
- axe-core: https://github.com/dequelabs/axe-core
- Browser Use: https://github.com/browser-use/browser-use
- Composio: https://github.com/ComposioHQ/composio
- Mixpost: https://github.com/inovector/mixpost
- n8n: https://github.com/n8n-io/n8n
- Remotion: https://github.com/remotion-dev/remotion
- Vercel Agent Skills: https://github.com/vercel-labs/agent-skills
- Instagram API oficial: https://developers.facebook.com/docs/instagram/platform/instagram-api
