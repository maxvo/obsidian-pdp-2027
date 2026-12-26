---
codigo: KR 2.1.2
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Dominar o ecossistema Databricks para avaliar trade-offs frente à infraestrutura atual]]"
meta: 1
atual: 0
unidade: estudo comparativo
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.1.2 — Produzir 1 matriz comparativa de trade-offs cobrindo 100% dos pilares da ML Platform no Databricks

> [!note] Critério de Sucesso
> Produzir **1 estudo comparativo de trade-offs** cobrindo **100% dos pilares da ML Platform** (Feature Store, Model Registry/Valuation, Observabilidade, Serving/Latência, Governança e FinOps) entre a infraestrutura atual e o Databricks para embasar a decisão de adoção.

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
