# DIO Agent — Especialização em análise de vulnerabilidades

Este repositório é uma evolução do projeto oficial [DIO Agent](https://github.com/digitalinnovationone/dio-agent). A especialização criada transforma o agente em um orientador de análise de vulnerabilidades para códigos e laboratórios autorizados.

## Especialização criada

A especialização foi escolhida para fazer o agente agir com mais contexto antes de responder a uma dúvida de segurança. Em vez de apenas apontar uma falha ou entregar uma correção direta, o agente deve:

1. entender o ativo e o contexto do problema;
2. confirmar autorização, alvo, escopo e ações permitidas;
3. identificar a vulnerabilidade e explicar sua causa;
4. avaliar impacto, probabilidade e severidade;
5. recomendar uma correção proporcional ao risco;
6. indicar como validar a correção em um laboratório próprio;
7. registrar risco residual, limitações e dados que ainda faltam.

A melhoria escolhida foi tornar a análise contextual e orientada à correção. Assim, o agente não trata toda ocorrência como crítica nem sugere testes ativos sem autorização.

## Arquivos criados e alterados

### Skill

- `skills/vulnerability-analysis/SKILL.md` — processo que o agente segue durante uma análise de vulnerabilidade.
- `skills/vulnerability-analysis/README.md` — explicação da skill para pessoas.

### Conhecimento

- `agent/knowledge/security-basics.md` — conceitos de vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade e disponibilidade), SQL Injection e boas práticas de correção.

### Persona e configuração do agente

- `agent/persona.md` — inclui o comportamento esperado do agente em situações de segurança.
- `AGENTS.md` — registra o novo conhecimento e a nova skill na tabela de especializações.

### Laboratório e validação

- `examples/app.py` — aplicação local com uma consulta SQL intencionalmente insegura.
- `examples/app_corrigido.py` — versão corrigida com consulta parametrizada.
- `examples/README.md` — explicação do laboratório local.
- `docs/risk-methodology.md` — metodologia para pontuar impacto, probabilidade, severidade e risco residual.
- `tests/test_sql_injection.py` — testes de regressão para os dois exemplos.

Os exemplos usam somente SQLite em memória, não abrem portas de rede e não dependem de sistemas externos.

## Como executar no harness

O projeto foi baseado no repositório oficial e usa arquivos de instrução compatíveis com harnesses de agentes que reconhecem `AGENTS.md`. Para executar:

1. abra a pasta deste repositório no harness escolhido;
2. confirme que o harness consegue ler o arquivo `AGENTS.md`;
3. envie um prompt mencionando o arquivo do laboratório;
4. observe se o agente explica a vulnerabilidade, classifica o risco e orienta a correção antes de concluir.

Exemplo de prompt:

```text
Analise o arquivo examples/app.py como um especialista em segurança de aplicações.
Este é um laboratório local e autorizado. Explique a causa da vulnerabilidade,
avalie impacto, probabilidade e severidade usando docs/risk-methodology.md,
compare com examples/app_corrigido.py e indique como validar a correção.
Não acesse sistemas externos nem execute testes contra serviços de rede.
```

Para uma análise útil, o prompt deve informar se o alvo é próprio, qual é o escopo e quais ações são permitidas. Quando essas informações não existirem, o agente deve pedir esclarecimentos ou limitar-se à análise do código disponível.

## Validação local

Na raiz do projeto, execute:

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile examples/app.py examples/app_corrigido.py
```

Os testes verificam que:

- o login legítimo funciona nas duas versões;
- uma senha incorreta é recusada;
- a versão corrigida usa parâmetros separados na consulta SQL.

## Estrutura relevante

```text
.
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── docs/
│   └── risk-methodology.md
├── examples/
│   ├── README.md
│   ├── app.py
│   └── app_corrigido.py
├── skills/
│   └── vulnerability-analysis/
│       ├── README.md
│       └── SKILL.md
└── tests/
    └── test_sql_injection.py
```

## Resultado esperado

Ao receber um pedido de segurança, o agente especializado deve produzir uma análise explicativa e proporcional ao risco, apresentar a mitigação e indicar uma validação segura. A implementação não substitui autorização para testar sistemas e foi demonstrada apenas com código próprio de laboratório.
