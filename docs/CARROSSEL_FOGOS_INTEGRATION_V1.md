# Integração do carrossel “NÃO É SÓ MEDO”

## O que esta branch integra

- manifesto canônico em jobs/CARROSSEL_FOGOS_REVEILLON_V1.json;
- gate determinístico em runtime/carousel_package_gate.py;
- testes de contrato, marca, CTA, assets e publicação;
- registro explícito de agentes, skills, proveniência e limites de execução.

## Fluxo operacional

1. Carregar o manifesto da peça.
2. Conferir brand lock e direção Rosé Editorial.
3. Validar GANCHO → PROBLEMA → DESENVOLVIMENTO → CTA.
4. Exigir background semanticamente relacionado ao bloco de texto.
5. Exigir asset canônico no repositório com estado/hash verificável.
6. Exigir revisão clínica da Dra. Larissa e aprovação humana final.
7. Manter publicação, agendamento, contato externo e gastos bloqueados.

Comando local:

```bash
python runtime/carousel_package_gate.py jobs/CARROSSEL_FOGOS_REVEILLON_V1.json
python -m unittest discover -s tests -v
```

## Estado atual desta peça

- Gancho “NÃO É SÓ MEDO”: aprovado na conversa.
- Direção visual e textos dos slides 2–5: reconciliados com referências da Library.
- Capa e CTA: arquivo/texto canônicos ainda não localizados no GitHub.
- Assets confirmados na Library: não significam upload no GitHub.
- Impeccable, Hallmark, Taste e Browser QA: registrados como referência/pin, sem execução comprovada nesta etapa.
- Perfis de agentes: incluídos como governança; subagentes LLM não foram executados.
- Publicação: bloqueada.

## Regra de verdade operacional

Este pacote é uma integração parcial e rastreável, não uma alegação de motor 100% operacional. A promoção só pode ocorrer após o gate retornar PASS, com assets finais, CTA canônico, recibos de QA e aprovação humana/clínica registradas.

Nenhuma atualização aqui publica, agenda, contata terceiros, gasta dinheiro ou altera outros projetos.
