---
codigo: O3.1
pilar: Ciência de Dados e Experimentação
foco: "[[010.3_Aprofundar fluência técnica em Ciência de Dados e Experimentação]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Construir fluência profunda em Machine Learning clássico e avaliação de modelos em produção

> [!info] Escopo do Objetivo
> Combinar fundamentos estatísticos sólidos de ML clássico com práticas modernas em dados tabulares bancários, conectando o estudo diretamente aos modelos em produção do time e à tradução de métricas offline em valor de negócio (Model Valuation).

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
