---
codigo: KR 1.1.3
pilar: Liderança e Pessoas
objetivo:
  - "[[Dominar mecânicas práticas de escuta ativa, 1-1s e feedback acionável]]"
meta: 1
atual: 0
unidade: ciclo 360 (nota >= 4,0)
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 1.1.3 — Realizar 1 ciclo formal de feedback 360° ascendente com nota mínima 4,0

> [!note] Critério de Sucesso
> Realizar **1 ciclo formal de feedback 360° ascendente** (adesão **≥ 80%**) atingindo nota **≥ 4,0/5,0** em clareza de direcionamento, escuta ativa e qualidade dos feedbacks.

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
