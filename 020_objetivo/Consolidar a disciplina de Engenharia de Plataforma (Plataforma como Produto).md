---
codigo: O2.3
pilar: Engenharia de ML, Software e Plataformas
foco: "[[010.2_Ser referência técnica em Engenharia de ML, Software e Plataformas]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Consolidar a disciplina de Engenharia de Plataforma (Plataforma como Produto)

> [!info] Escopo do Objetivo
> Aplicar práticas maduras de Engenharia de Plataforma na gestão da ML Platform e do Decision Engine: jornadas críticas (Golden Paths), métricas de adoção e experiência dos usuários internos (DevEx/CSAT) e roadmap orientado a valor.

## Resultados-Chave (KRs)

```base
filters:
  and:
    - file.inFolder("030_resultado")
    - file.hasLink(this.file)
formulas:
  progresso: 'if(meta && meta > 0, ((if(atual, atual, 0) / meta) * 100).round(0).toString() + "%", "—")'
properties:
  note.codigo:
    displayName: KR
  note.atual:
    displayName: Atual
  note.meta:
    displayName: Meta
  note.unidade:
    displayName: Unidade
  formula.progresso:
    displayName: Progresso
  note.status:
    displayName: Status
views:
  - type: table
    name: Resultados-Chave
    sort:
      - property: codigo
        direction: ASC
    order:
      - codigo
      - file.name
      - atual
      - meta
      - unidade
      - formula.progresso
      - status
```
