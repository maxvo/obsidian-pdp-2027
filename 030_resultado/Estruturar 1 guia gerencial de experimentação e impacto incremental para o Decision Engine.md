---
codigo: KR 3.2.2
pilar: Ciência de Dados e Experimentação
objetivo:
  - "[[Dominar experimentação online, inferência causal e paradigmas de personalização para o Decision Engine]]"
meta: 1
atual: 0
unidade: guia
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 3.2.2 — Estruturar 1 guia gerencial de experimentação e impacto incremental para o Decision Engine

> [!note] Critério de Sucesso
> Estruturar **1 guia gerencial de experimentação online e mensuração de impacto incremental** (desenho A/B, métricas guardrail, detecção de SRM e uplift) para embasar **100% das discussões de validação de novas iniciativas relevantes** do Decision Engine.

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
