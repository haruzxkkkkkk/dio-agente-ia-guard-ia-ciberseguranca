# Metodologia contextual de riscos

Esta escala é uma ferramenta educacional para comparar casos dentro do laboratório. Ela não substitui CVSS, não representa probabilidade estatística e não deve ser usada sem contexto.

A pontuação é calculada assim:

```text
pontuação = impacto × probabilidade
```

Impacto e probabilidade recebem valores de 1 a 5.

| Nível | Impacto | Probabilidade |
|---|---|---|
| 1 | Desprezível | Excepcional, com controles fortes |
| 2 | Limitado e reversível | Pouco provável, com vários pré-requisitos |
| 3 | Comprometimento relevante | Plausível em condições específicas |
| 4 | Dano grave a ativos | Provável, com poucos obstáculos |
| 5 | Perda crítica ou dano sistêmico | Muito provável em condições favoráveis |

As faixas são: 1 a 4, baixo; 5 a 11, moderado; 12 a 19, alto; 20 a 25, crítico.

Toda nota precisa de uma justificativa baseada no ativo, na exposição, nos privilégios e nas evidências disponíveis. Quando faltarem dados, o agente deve marcar o resultado como indeterminado em vez de inventar uma pontuação. Depois da correção, o risco residual deve ser reavaliado.
