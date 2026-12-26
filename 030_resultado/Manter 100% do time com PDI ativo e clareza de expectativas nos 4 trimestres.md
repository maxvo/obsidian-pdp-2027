---
codigo: KR 1.2.2
pilar: Liderança e Pessoas
objetivo:
  - "[[Acelerar o desenvolvimento individual, a segurança psicológica e a autonomia do time]]"
meta: 4
atual: 0
unidade: revisões trimestrais (100% time)
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 1.2.2 — Manter 100% do time com PDI ativo e clareza de expectativas nos 4 trimestres

> [!note] Critério de Sucesso
> Manter **100% do time com PDI individual estruturado** e revisado nos **4 ciclos trimestrais**, com clareza documentada de expectativas de papel e trilha de evolução.

## Entregáveis

```base
filters:
  and:
    - file.inFolder("040_entrega")
    - file.hasLink(this.file)
properties:
  note.tipo:
    displayName: Tipo
  note.status:
    displayName: Status
  note.quarter:
    displayName: Quarter
  note.startDate:
    displayName: Início
  note.dueDate:
    displayName: Prazo
views:
  - type: table
    name: Entregáveis
    sort:
      - property: startDate
        direction: ASC
      - property: file.name
        direction: ASC
    order:
      - file.name
      - tipo
      - status
      - quarter
      - startDate
      - dueDate
```

## Evidências e Progresso

- 
