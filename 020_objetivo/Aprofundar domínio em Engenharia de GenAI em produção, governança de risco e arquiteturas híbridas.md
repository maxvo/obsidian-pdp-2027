---
codigo: O2.4
pilar: Engenharia de ML, Software e Plataformas
foco: "[[010.2_Ser referência técnica em Engenharia de ML, Software e Plataformas]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Aprofundar domínio em Engenharia de GenAI em produção, governança de risco e arquiteturas híbridas

> [!info] Escopo do Objetivo
> Construir repertório sólido sobre operação segura de GenAI em escala bancária (evals, observabilidade, MRM/OWASP, protocolos MCP/A2A) e estudar cenários de arquitetura híbrida combinando GenAI com ML clássico e serviços de baixa latência.

## Resultados-Chave (KRs)

```base
filters:
  and:
    - file.inFolder("030_resultado")
    - file.hasLink(this.file)
formulas:
  progresso: 'if(meta && meta > 0, ((if(atual, atual, 0) / meta) * 100).round(0).toString() + "%", "—")'
properties:
  note.codigo:
    displayName: KR
  note.atual:
    displayName: Atual
  note.meta:
    displayName: Meta
  note.unidade:
    displayName: Unidade
  formula.progresso:
    displayName: Progresso
  note.status:
    displayName: Status
views:
  - type: table
    name: Resultados-Chave
    sort:
      - property: codigo
        direction: ASC
    order:
      - codigo
      - file.name
      - atual
      - meta
      - unidade
      - formula.progresso
      - status
```
