---
codigo: KR 2.3.1
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Consolidar a disciplina de Engenharia de Plataforma (Plataforma como Produto)]]"
meta: 1
atual: 0
unidade: livro
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.3.1 — Concluir 1 livro referência em Engenharia de Plataforma voltado a liderança técnica e produto

> [!note] Critério de Sucesso
> Concluir **1 livro referência em Engenharia de Plataforma** (*Platform Engineering: A Guide for Technical, Product, and People Leaders*) com síntese de princípios aplicáveis à ML Platform e ao Decision Engine.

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
