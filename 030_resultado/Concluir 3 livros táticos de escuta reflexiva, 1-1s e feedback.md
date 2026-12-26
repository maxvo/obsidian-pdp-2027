---
codigo: KR 1.1.1
pilar: Liderança e Pessoas
objetivo:
  - "[[Dominar mecânicas práticas de escuta ativa, 1-1s e feedback acionável]]"
meta: 3
atual: 0
unidade: livros
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 1.1.1 — Concluir 3 livros táticos de escuta reflexiva, 1:1s e feedback

> [!note] Critério de Sucesso
> Concluir **3 livros táticos** de escuta reflexiva, condução de 1:1s e mecânica de feedback, cada um com síntese prática aplicada à rotina de gestão.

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
