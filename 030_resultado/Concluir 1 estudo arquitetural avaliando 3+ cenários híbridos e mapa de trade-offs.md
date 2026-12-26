---
codigo: KR 2.4.2
pilar: Engenharia de ML, Software e Plataformas
objetivo:
  - "[[Aprofundar domínio em Engenharia de GenAI em produção, governança de risco e arquiteturas híbridas]]"
meta: 2
atual: 0
unidade: estudo e mapa
status: backlog
tags:
  - pdp-2027
  - kr
---

# KR 2.4.2 — Concluir 1 estudo arquitetural avaliando 3+ cenários híbridos e mapa de trade-offs

> [!note] Critério de Sucesso
> Concluir **1 estudo arquitetural aprofundado** avaliando **≥ 3 cenários/padrões híbridos** (GenAI + ML clássico + serviços de baixa latência) e documentar **1 mapa de possibilidades e trade-offs** para futuras decisões.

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
