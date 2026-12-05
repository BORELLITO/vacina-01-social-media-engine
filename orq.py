#!/usr/bin/env python3
"""VACINA01: gatekeeper deterministico local.

Nao chama LLM, sites nem editor. Quando recebe --editorial-brief, conecta o
contrato editorial ao mesmo gate do runflow sem alterar o comportamento legado.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "src" else HERE
VALID_STATES = {'DISCOVERY', 'BRIEFING', 'DIRECAO_VISUAL', 'TESTE_CURTO', 'EDICAO', 'QA', 'APROVACAO', 'PUBLICAVEL', 'PUBLICADO', 'REPROVADO', 'BLOQUEADO'}


def editorial_result(brief_path: Path | None, mode: str = 'production') -> dict | None:
    if brief_path is None:
        return None
    sys.path.insert(0, str(ROOT / 'runtime'))
    from editorial_contract import validate_brief
    brief = json.loads(brief_path.read_text(encoding='utf-8'))
    return validate_brief(brief, mode)


def check(job, target, editorial=None):
    problems = []
    if job.get('estado') not in VALID_STATES:
        problems.append('estado invalido')
    if target in {'TESTE_CURTO', 'EDICAO', 'QA', 'APROVACAO', 'PUBLICAVEL', 'PUBLICADO'}:
        if not job.get('frames_visuais_auditados'):
            problems.append('falta frame visual comparado à referencia')
    if target in {'EDICAO', 'QA', 'APROVACAO', 'PUBLICAVEL', 'PUBLICADO'}:
        if not job.get('amostra_curtissima_aprovada'):
            problems.append('teste de 3-5s sem aprovacao visual')
    if target in {'PUBLICAVEL', 'PUBLICADO'}:
        for key, label in [('consentimento_uso_imagem', 'consentimento de imagem'), ('validacao_clinica_larissa', 'validacao clinica Larissa'), ('aprovacao_estetica_final', 'aprovacao estetica final'), ('licenca_trilha', 'licenca da trilha'), ('fontes_e_marca_verificados', 'marca/fontes comprovados')]:
            if not job.get(key):
                problems.append('falta ' + label)
    if target == 'PUBLICADO' and not job.get('autorizacao_publicar'):
        problems.append('falta autorizacao de publicacao')
    if job.get('qualidade_v11') is True:
        from quality_gate import check_strict
        problems.extend(check_strict(job, target))
    if editorial is not None and editorial.get('status') != 'PASS':
        errors = ', '.join(item.get('code', 'UNKNOWN') for item in editorial.get('errors', []))
        problems.append('contrato editorial bloqueado' + (f': {errors}' if errors else ''))
    return problems


def main(argv):
    parser = argparse.ArgumentParser(description='VACINA01 - gate deterministico')
    parser.add_argument('command', choices=['validate'])
    parser.add_argument('job', type=Path)
    parser.add_argument('stage', nargs='?', default=None)
    parser.add_argument('--editorial-brief', type=Path, default=None)
    parser.add_argument('--editorial-mode', choices=['draft', 'research', 'production'], default='production')
    args = parser.parse_args(argv[1:])
    job = json.loads(args.job.read_text(encoding='utf8'))
    target = args.stage or job['estado']
    editorial = editorial_result(args.editorial_brief, args.editorial_mode)
    errors = check(job, target, editorial)
    result = {'job': job['id'], 'etapa': target, 'status': 'BLOQUEADO' if errors else 'VALIDO', 'motivos': errors}
    if editorial is not None:
        result['editorial_contract'] = editorial
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
