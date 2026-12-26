---
codigo: KR 2.1.1
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Dominar o ecossistema Databricks para avaliar trade-offs frente à infraestrutura atual]]"
meta: 4
atual: 0
unidade: trilhas e certificação
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.1.1 — Concluir 3 trilhas técnicas de Databricks e obter 1 certificação oficial ML Associate

> [!note] Critério de Sucesso
> Concluir **3 trilhas técnicas de Databricks** (Plataforma/Unity Catalog, ML Stack e Well-Architected/FinOps) e obter **1 certificação oficial Databricks** (*Certified Machine Learning Associate*).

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
