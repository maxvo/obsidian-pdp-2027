---
codigo: KR 3.1.2
pilar: Ciência de Dados e Experimentação
objetivo:
  - "[[Construir fluência profunda em Machine Learning clássico e avaliação de modelos em produção]]"
meta: 1
atual: 0
unidade: framework
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 3.1.2 — Consolidar 1 framework gerencial de Model Valuation para 100% das famílias de modelos

> [!note] Critério de Sucesso
> Consolidar **1 framework gerencial de Model Valuation** (ponte entre métricas offline de ML, calibração/drift e impacto de negócio) aplicável a **100% das famílias de modelos** do ecossistema.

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
