---
codigo: O1.1
pilar: Liderança e Pessoas
foco: "[[010.1_Ser referência na liderança e desenvolvimento de pessoas]]"
status: active
tags:
  - pdp-2027
  - objetivo
---

# Dominar mecânicas práticas de escuta ativa, 1:1s e feedback acionável

> [!info] Escopo do Objetivo
> Sair do nível conceitual para a prática deliberada das mecânicas centrais de liderança de pessoas: escuta reflexiva profunda, 1:1s estruturadas e ciclos consistentes de feedback acionável (SBI) registrados formalmente.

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
