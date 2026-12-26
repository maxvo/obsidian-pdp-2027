---
codigo: KR 3.1.1
pilar: Ciência de Dados e Experimentação
objetivo:
  - "[[Construir fluência profunda em Machine Learning clássico e avaliação de modelos em produção]]"
meta: 5
atual: 0
unidade: livros e análises
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 3.1.1 — Concluir 2 livros de ML clássico e tabular e realizar 3+ sessões de análise de modelos em produção

> [!note] Critério de Sucesso
> Concluir **2 livros estruturais** (*ISLP* para intuição estatística + *Machine Learning for Tabular Data* para prática moderna em dados tabulares) e realizar **≥ 3 sessões de análise técnica** sobre modelos reais em produção do ecossistema do time.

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
