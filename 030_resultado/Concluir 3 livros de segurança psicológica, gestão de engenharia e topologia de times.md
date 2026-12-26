---
codigo: KR 1.2.1
pilar: Liderança e Pessoas
objetivo:
  - "[[Acelerar o desenvolvimento individual, a segurança psicológica e a autonomia do time]]"
meta: 3
atual: 0
unidade: livros
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 1.2.1 — Concluir 3 livros de segurança psicológica, gestão de engenharia e topologia de times

> [!note] Critério de Sucesso
> Concluir **3 livros** de segurança psicológica, sistemas de gestão de engenharia e topologia de times, cada um acompanhado de plano prático de aplicação no squad.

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
