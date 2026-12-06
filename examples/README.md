# Exemplo local de análise

`app.py` contém um login intencionalmente vulnerável em uma base SQLite temporária. A consulta junta os valores recebidos do usuário à string SQL.

`app_corrigido.py` mantém o mesmo cadastro de teste, mas envia os valores separadamente por meio de parâmetros do driver.

Os dois arquivos usam somente um banco em memória e não abrem portas de rede. Eles existem para que a skill `vulnerability-analysis` possa explicar a causa, avaliar o impacto e comparar o comportamento antes e depois da correção.
