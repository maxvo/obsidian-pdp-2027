---
codigo: KR 2.2.1
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Elevar o repertório em Engenharia de Software e consolidar cultura de SRE no ecossistema]]"
meta: 2
atual: 0
unidade: livros
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.2.1 — Concluir 2 livros de referência em Sistemas Distribuídos e SRE com síntese de trade-offs

> [!note] Critério de Sucesso
> Concluir **2 livros de referência** em Sistemas Distribuídos (*Designing Data-Intensive Applications*) e SRE (*Site Reliability Engineering — Google*), consolidando síntese de trade-offs e princípios aplicáveis ao ecossistema do time.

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
