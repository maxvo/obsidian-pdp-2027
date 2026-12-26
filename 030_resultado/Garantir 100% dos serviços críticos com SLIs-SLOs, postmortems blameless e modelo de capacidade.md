---
codigo: KR 2.2.2
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Elevar o repertório em Engenharia de Software e consolidar cultura de SRE no ecossistema]]"
meta: 3
atual: 0
unidade: pilares SRE
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.2.2 — Garantir 100% dos serviços críticos com SLIs/SLOs, postmortems blameless e modelo de capacidade

> [!note] Critério de Sucesso
> Garantir **100% dos serviços críticos** (Decision Engine e ML Platform) com **SLIs/SLOs definidos e acompanhados**, **100% dos incidentes relevantes** cobertos por postmortems blameless e **1 modelo explícito de capacidade / Error Budget** (produto × confiabilidade e redução de toil).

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
