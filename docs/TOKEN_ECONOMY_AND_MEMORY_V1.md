# Memória e economia de contexto — V1

Este repositório versiona o motor, as decisões e os recibos técnicos. O protocolo abaixo reduz leitura repetida sem inventar sincronização com Library, Drive ou Sheets.

## Perfis mínimos

```bash
python runtime/context_manifest.py --mode STATUS
python runtime/context_manifest.py --mode START
python runtime/context_manifest.py --mode PRODUCAO
python runtime/context_manifest.py --mode AUDITORIA
python runtime/context_manifest.py --mode REEL
```

Cada recibo lista somente os arquivos necessários, tamanho e SHA-256. Se o hash não mudou, o conteúdo não precisa ser reencaminhado ao próximo ciclo. Binários, credenciais, contatos privados e histórico integral ficam fora do contexto padrão.

## Auditoria de governança

```bash
python scripts/governance_audit.py --json-out reports/GOVERNANCE_AUDIT.json
python -m unittest discover -s tests -v
```

O gate bloqueia deriva de arquivos duplicados, estado de publicação inseguro, registros de agentes que aleguem automação sem prova e afirmações obsoletas sobre o GitHub.

## Verdade operacional

- Versionamento no GitHub e recibos determinísticos locais estão disponíveis.
- Os perfis de agentes não provam subagentes LLM ativos.
- O repositório não prova escrita automática de memória na Library ou no Sheets.
- Aprovação clínica, estética e publicação continuam humanas.
- Uma decisão, aprovação, rejeição, novo ativo, QA, custo, publicação ou rollback exige registro de volta nas fontes canônicas correspondentes.

O protocolo é um contrato de governança; ele não substitui a conexão real nem transforma uma proposta em aprovação.
