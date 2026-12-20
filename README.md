# Desafio 3 — DIO Agent Cyber

Esta pasta reúne a orientação do DIO Agent para análise defensiva de vulnerabilidades em servidores.

- [`SKILL.md`](SKILL.md): guia para interpretar relatórios, priorizar correções e validar mudanças com segurança.
- [`app.py`](app.py): arquivo da aplicação deste desafio.

Use a skill apenas em relatórios ou ambientes sob autorização. A análise é conduzida em etapas, com foco em correção e aprendizado.

## Como funciona o app.py

O `app.py` implementa funções para criar e verificar hashes de senhas e fazer login usando SQLite. Ele não inicia uma tela nem um servidor: apenas define funções que outro código pode chamar.

1. `gerar_hash_senha(senha)` cria um salt aleatório, combina-o com a senha e calcula um hash PBKDF2-SHA256 com 600 mil iterações. O resultado guarda o algoritmo, o número de iterações, o salt e o hash. O salt faz com que senhas iguais gerem hashes diferentes.
2. `verificar_hash_senha(senha, hash_armazenado)` valida o formato, recalcula o hash com a senha informada e o salt armazenado e compara os resultados com `hmac.compare_digest`.
3. `fazer_login(usuario, senha)` consulta `banco_de_dados.db` para encontrar o usuário e verifica a senha contra o hash armazenado. A consulta usa parâmetros SQL (`?`) em vez de concatenar o texto do usuário. Retorna `Acesso Permitido!` ou `Acesso Negado!`.

Para funcionar, o banco precisa ter uma tabela `usuarios` com as colunas `username` e `password`. A coluna `password` deve guardar o hash gerado por `gerar_hash_senha`, não a senha original. Se a tabela não existir, a consulta dará erro. A conexão com o banco é fechada mesmo se ocorrer uma falha durante a consulta.

A codificação Base64 usada para guardar os componentes do hash não é criptografia. O objetivo é armazenar a senha de forma que não seja recuperada diretamente como texto puro.
