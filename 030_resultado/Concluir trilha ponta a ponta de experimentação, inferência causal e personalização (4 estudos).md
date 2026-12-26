---
codigo: KR 3.2.1
pilar: Ciência de Dados e Experimentação
objetivo:
  - "[[Dominar experimentação online, inferência causal e paradigmas de personalização para o Decision Engine]]"
meta: 4
atual: 0
unidade: estudos
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 3.2.1 — Concluir trilha ponta a ponta de experimentação, inferência causal e personalização (4 estudos)

> [!note] Critério de Sucesso
> Concluir os **4 estudos da trilha ponta a ponta**: fundamentos estatísticos de testes A/B, *Trustworthy Online Controlled Experiments* (Kohavi), *Causal Inference in Python* (Matheus Facure) e paradigmas de personalização em escala (ranking, recommenders e contextual bandits).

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
