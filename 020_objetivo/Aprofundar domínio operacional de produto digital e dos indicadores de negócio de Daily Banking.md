---
codigo: O4.2
pilar: Negócio, Produto e Relacionamento
foco: "[[010.4_Fortalecer relacionamento, visão de negócio e produto]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Aprofundar domínio operacional de produto digital e dos indicadores de negócio de Daily Banking

> [!info] Escopo do Objetivo
> Aprofundar conhecimento sobre como produtos digitais de excelência são descobertos e evoluídos em parceria com engenharia, somado ao domínio prático das jornadas, funis e indicadores das três verticais de Daily Banking (Contas, Cartões e Pagamentos).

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
