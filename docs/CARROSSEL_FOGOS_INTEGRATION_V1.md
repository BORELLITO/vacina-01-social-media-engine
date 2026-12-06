# Integração do carrossel “NÃO É SÓ MEDO”

## O que esta branch integra

- manifesto canônico em jobs/CARROSSEL_FOGOS_REVEILLON_V1.json;
- gate determinístico em runtime/carousel_package_gate.py;
- testes de contrato, marca, CTA, assets e publicação;
- capa e slides 2–5 materializados em assets/carousel_fogos/;
- derivados normalizados 1080×1350 preservados na mesma pasta, com origem e hashes registrados;
- SHA-256 dos cinco assets registrados no manifesto;
- perfil CARROSSEL no cockpit e na economia de contexto;
- registro explícito de agentes, skills, proveniência e limites de execução.

## Fluxo operacional

1. Carregar o manifesto da peça.
2. Conferir brand lock e direção Rosé Editorial.
3. Validar GANCHO → PROBLEMA → DESENVOLVIMENTO → CTA.
4. Exigir background semanticamente relacionado ao bloco de texto.
5. Exigir asset canônico no repositório com estado/hash verificável.
6. Conferir dimensão contratual 1080×1350 e registrar a derivação determinística quando a fonte divergir.
7. Exigir revisão clínica da Dra. Larissa e aprovação humana final.
8. Manter publicação, agendamento, contato externo e gastos bloqueados.

Comando local:

python runtime/carousel_package_gate.py jobs/CARROSSEL_FOGOS_REVEILLON_V1.json
python -m unittest discover -s tests -v

## Estado atual desta peça

- Gancho “NÃO É SÓ MEDO”: aprovado na conversa.
- Capa e slides 2–5: materializados na branch com SHA-256 e referência Library.
- Arquivos fonte originais: 1122×1402 px; derivados normalizados: 1080×1350 px, conferidos por identify e SHA-256 registrado no manifesto. Os originais foram preservados para rollback.
- Gate de privacidade: os derivados finais são hash-blocked; fontes originais só passam quando explicitamente vinculadas no manifesto com source_asset/source_sha256. Divergência dessas fontes no checkout de merge vira aviso, não libera mídia não registrada.
- Slide 6/CTA: arquivo e copy canônicos ainda não localizados; gate permanece bloqueado.
- CI técnico do PR #7: 5/5 checks concluídos com sucesso no head `80b00b8` (`80b00b814487518424f8fe295f6fe72e53c14b34`). Isso valida os checks determinísticos do branch, mas não substitui o CTA canônico, receipts nominais, QA visual/browser, validação clínica ou aprovação de merge/publicação.
- Impeccable, Hallmark, Taste e Browser QA: registrados como referência/pin, sem execução comprovada nesta etapa.
- Perfis de agentes: incluídos como governança; subagentes LLM não foram executados.
- Receipts nominais de aprovação clínica/visual: ainda não registrados no repositório.
- Publicação: bloqueada.

## Regra de verdade operacional

Este pacote é uma integração parcial e rastreável, não uma alegação de motor 100% operacional. A promoção só pode ocorrer após o gate retornar PASS, com CTA canônico, receipts de QA e aprovação humana/clínica registradas.

Nenhuma atualização aqui publica, agenda, contata terceiros, gasta dinheiro ou altera outros projetos.
