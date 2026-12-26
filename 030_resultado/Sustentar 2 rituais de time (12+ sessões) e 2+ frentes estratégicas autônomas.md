---
codigo: KR 1.2.3
pilar: Liderança e Pessoas
objetivo:
  - "[[Acelerar o desenvolvimento individual, a segurança psicológica e a autonomia do time]]"
meta: 12
atual: 0
unidade: sessões de rituais
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 1.2.3 — Sustentar 2 rituais de time (12+ sessões) e 2+ frentes estratégicas autônomas

> [!note] Critério de Sucesso
> Implantar e sustentar **2 rituais recorrentes de time** (RFCs blameless + demos técnicas) totalizando **≥ 12 sessões no ano** e promover **≥ 2 frentes técnicas estratégicas** conduzidas com autonomia pelo time.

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
