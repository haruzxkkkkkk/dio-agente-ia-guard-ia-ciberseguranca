# Fundamentos de segurança

## Vulnerabilidade, ameaça e risco

Uma vulnerabilidade é uma fraqueza técnica, de configuração ou de processo que pode ser explorada. Uma ameaça é um agente ou evento capaz de aproveitar essa fraqueza. Risco é a combinação entre a probabilidade de exploração e o impacto esperado.

A análise deve manter esses conceitos separados. Um problema pode existir no código sem estar exposto à rede, e uma falha exposta pode ter impactos diferentes conforme os dados e privilégios envolvidos.

## Tríade CIA

A confidencialidade trata de impedir acesso indevido a informações. A integridade trata de evitar alterações não autorizadas. A disponibilidade trata de manter sistemas e dados acessíveis quando necessários.

Ao avaliar uma vulnerabilidade, descreva qual parte da tríade é afetada e qual consequência foi observada ou pode ser esperada dentro do escopo autorizado.

## SQL Injection

SQL Injection ocorre quando dados controlados por uma pessoa são incorporados a uma consulta SQL sem separação adequada entre código e valores. Em Python, concatenar diretamente uma entrada em uma string de consulta pode permitir que a entrada altere a interpretação da instrução.

A correção usual é usar consultas parametrizadas, nas quais o driver recebe o comando e os valores separadamente. Validação de entrada, menor privilégio no banco e logs complementam a correção, mas não substituem a parametrização.

A classificação relacionada é CWE-89, Improper Neutralization of Special Elements used in an SQL Command. O MITRE ATT&CK T1190, Exploit Public-Facing Application, pode ser considerado quando a exploração ocorre contra uma aplicação exposta; a relação depende do cenário.

## Como validar uma correção

Uma validação responsável compara o comportamento antes e depois da mudança. O caso legítimo deve continuar funcionando. Entradas malformadas devem ser tratadas como valores ou rejeitadas, sem alterar a consulta. O teste deve ocorrer somente em aplicação e banco pertencentes ao laboratório.

## Boas práticas gerais

Use contas com o menor privilégio necessário, mantenha dependências atualizadas, registre eventos relevantes e proteja segredos fora do código. Separe desenvolvimento, testes e produção. Em caso de dúvida sobre autorização ou escopo, interrompa o teste prático e peça contexto.
