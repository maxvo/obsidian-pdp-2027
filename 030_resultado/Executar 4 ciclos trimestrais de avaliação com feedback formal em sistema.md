---
codigo: KR 1.1.2
pilar: Liderança e Pessoas
objetivo:
  - "[[Dominar mecânicas práticas de escuta ativa, 1-1s e feedback acionável]]"
meta: 4
atual: 0
unidade: ciclos trimestrais
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 1.1.2 — Executar 4 ciclos trimestrais de avaliação com feedback formal em sistema

> [!note] Critério de Sucesso
> Executar **4 ciclos trimestrais** de avaliação com feedback formal lançado em sistema para **100% do time** e manter **≥ 85% de realização das 1:1s planejadas** com pauta estruturada.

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
