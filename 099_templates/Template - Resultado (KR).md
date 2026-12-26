---
codigo: KR ?.?.?
pilar: ""
objetivo:
  - "[[]]"
meta: 1
atual: 0
unidade: ""
status: backlog
tags:
  - pdp-2027
  - kr
---

# {{title}}

> [!note] Critério de Sucesso
> Descreva aqui a meta numérica e verificável deste KR.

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
