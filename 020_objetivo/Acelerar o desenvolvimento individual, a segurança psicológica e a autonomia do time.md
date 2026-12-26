---
codigo: O1.2
pilar: Liderança e Pessoas
foco: "[[010.1_Ser referência na liderança e desenvolvimento de pessoas]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Acelerar o desenvolvimento individual, a segurança psicológica e a autonomia do time

> [!info] Escopo do Objetivo
> Estruturar o ambiente, os rituais e o acompanhamento individual necessários para que cada pessoa do time tenha clareza de expectativas, espaço seguro para contribuir, visibilidade técnica e autonomia crescente.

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
