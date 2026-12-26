---
codigo: KR 2.4.1
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Aprofundar domínio em Engenharia de GenAI em produção, governança de risco e arquiteturas híbridas]]"
meta: 4
atual: 0
unidade: estudos e checklist
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.4.1 — Concluir 3 estudos de GenAI em produção e consolidar 1 checklist completo de governança

> [!note] Critério de Sucesso
> Concluir **3 estudos estruturados** de produção e governança de GenAI (Evals/Observabilidade, Segurança/MRM/OWASP + MCP/A2A, e AI Search/Unity Gateway) consolidando **1 checklist gerencial de governança e prontidão** (100% dos critérios críticos mapeados).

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
