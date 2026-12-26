---
codigo: KR 2.3.2
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Consolidar a disciplina de Engenharia de Plataforma (Plataforma como Produto)]]"
meta: 4
atual: 0
unidade: revisões trimestrais
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.3.2 — Mapear 100% dos Golden Paths, instituir 2+ métricas DevEx/CSAT e revisar roadmap 4x ao ano

> [!note] Critério de Sucesso
> Mapear **100% das jornadas críticas (Golden Paths)** dos usuários internos da ML Platform e do Decision Engine, instituir **≥ 2 métricas contínuas de adoção / experiência (DevEx ou CSAT interno)** e manter **1 roadmap de plataforma orientado a valor** com **4 revisões trimestrais**.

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
