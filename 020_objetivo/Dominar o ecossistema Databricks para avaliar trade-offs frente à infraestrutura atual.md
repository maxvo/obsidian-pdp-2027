---
codigo: O2.1
pilar: Engenharia de ML, Software e Plataformas
foco: "[[010.2_Ser referência técnica em Engenharia de ML, Software e Plataformas]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Dominar o ecossistema Databricks para avaliar trade-offs frente à infraestrutura atual

> [!info] Escopo do Objetivo
> Aprofundar conhecimento nas capacidades do ecossistema Databricks (governança, ML stack e FinOps) para compará-las com rigor frente à infraestrutura atual e embasar decisões conscientes de adoção (total, parcial ou não adoção).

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
