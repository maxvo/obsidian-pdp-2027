---
codigo: KR 4.1.1
pilar: Negócio, Produto e Relacionamento
objetivo:
  - "[[Construir relacionamento ativo, cadência e influência junto às áreas de negócio e produto]]"
meta: 24
atual: 0
unidade: conversas
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 4.1.1 — Mapear 100% dos stakeholders-chave e realizar 24+ conversas estruturadas com negócio e produto

> [!note] Critério de Sucesso
> Mapear **100% dos stakeholders-chave** de negócio e produto (Daily Banking e áreas consumidoras do Decision Engine / ML Platform) e realizar **≥ 24 conversas estruturadas** de descoberta e alinhamento no ano (média de 2 por mês) fora das agendas puramente técnicas.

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
