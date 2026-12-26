---
codigo: KR 4.2.1
pilar: Negócio, Produto e Relacionamento
objetivo:
  - "[[Aprofundar domínio operacional de produto digital e dos indicadores de negócio de Daily Banking]]"
meta: 2
atual: 0
unidade: livros
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 4.2.1 — Concluir 2 livros referência em liderança de produto digital e cultura de experimentação em negócios

> [!note] Critério de Sucesso
> Concluir **2 livros referência** (*Empowered* — Marty Cagan e *Experimentation Works* — Stefan Thomke) com síntese prática aplicada à parceria entre engenharia, produto e áreas de negócio.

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
