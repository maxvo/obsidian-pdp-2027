---
codigo: O4.1
pilar: Negócio, Produto e Relacionamento
foco: "[[010.4_Fortalecer relacionamento, visão de negócio e produto]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Construir relacionamento ativo, cadência e influência junto às áreas de negócio e produto

> [!info] Escopo do Objetivo
> Sair de uma atuação restrita à bolha técnica para construir relacionamento recorrente com stakeholders de negócio e produto: ouvir dores na fonte, comunicar entregas e trade-offs em linguagem de valor e originar oportunidades conjuntas de impacto.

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
