---
codigo: O2.2
pilar: Engenharia de ML, Software e Plataformas
foco: "[[010.2_Ser referência técnica em Engenharia de ML, Software e Plataformas]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Elevar o repertório em Engenharia de Software e consolidar cultura de SRE no ecossistema

> [!info] Escopo do Objetivo
> Aprofundar repertório em sistemas distribuídos e Site Reliability Engineering, patrocinando mecanismos gerenciais de confiabilidade (SLIs/SLOs, Error Budgets, postmortems blameless e gestão de toil) no ecossistema do time.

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
