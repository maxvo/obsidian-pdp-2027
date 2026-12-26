---
codigo: KR 4.2.2
pilar: Negócio, Produto e Relacionamento
objetivo:
  - "[[Aprofundar domínio operacional de produto digital e dos indicadores de negócio de Daily Banking]]"
meta: 6
atual: 0
unidade: verticais e cases
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 4.2.2 — Mapear 100% dos indicadores das 3 verticais de Daily Banking e validar 3+ cases de impacto

> [!note] Critério de Sucesso
> Mapear **100% dos indicadores-chave e jornadas** das **3 verticais de Daily Banking** (Contas, Cartões e Pagamentos) relevantes para personalização e validar **≥ 3 cases de impacto de negócio** do Decision Engine em conjunto com as áreas parceiras.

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
