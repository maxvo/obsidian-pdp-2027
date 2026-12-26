---
codigo: O3.2
pilar: Ciência de Dados e Experimentação
foco: "[[010.3_Aprofundar fluência técnica em Ciência de Dados e Experimentação]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Dominar experimentação online, inferência causal e paradigmas de personalização para o Decision Engine

> [!info] Escopo do Objetivo
> Construir domínio de ponta a ponta em experimentação controlada (da base estatística de testes A/B à arquitetura de plataforma), inferência causal/uplift e métodos modernos de personalização para sustentar decisões confiáveis no Decision Engine.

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
