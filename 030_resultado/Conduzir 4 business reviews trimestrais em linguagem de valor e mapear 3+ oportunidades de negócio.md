---
codigo: KR 4.1.2
pilar: Negócio, Produto e Relacionamento
objetivo:
  - "[[Construir relacionamento ativo, cadência e influência junto às áreas de negócio e produto]]"
meta: 7
atual: 0
unidade: reviews e oportunidades
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 4.1.2 — Conduzir 4 business reviews trimestrais em linguagem de valor e mapear 3+ oportunidades de negócio

> [!note] Critério de Sucesso
> Conduzir **4 business reviews trimestrais** com stakeholders de negócio/produto apresentando impacto, adoção e trade-offs de capacidade em linguagem orientada a valor (não técnica), e documentar **≥ 3 oportunidades qualificadas de negócio** originadas dessas interações.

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
