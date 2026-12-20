# Fundamentos de segurança da informação

Este guia apresenta conceitos básicos para reconhecer e reduzir riscos de segurança em sistemas. O foco é preventivo e defensivo.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza em um sistema, processo ou configuração que pode ser aproveitada. Exemplos: software desatualizado, permissões excessivas ou uma senha armazenada em texto puro.
- **Ameaça:** uma situação, evento ou agente capaz de causar dano. Pode ser malicioso, como uma tentativa de invasão, ou acidental, como a exclusão indevida de dados.
- **Risco:** a possibilidade de uma ameaça aproveitar uma vulnerabilidade e causar impacto. A avaliação considera a probabilidade e a gravidade das consequências no contexto do sistema.

Exemplo: uma conta administrativa sem autenticação multifator pode ser uma vulnerabilidade; o roubo da senha é uma ameaça; o acesso indevido e a alteração de dados representam o risco e seu possível impacto.

Uma vulnerabilidade não significa, por si só, que houve um ataque. Da mesma forma, uma ameaça só representa um risco concreto quando há condições para que ela cause impacto.

## Tríade CIA

A tríade CIA reúne três objetivos fundamentais da segurança da informação. CIA vem dos termos em inglês *Confidentiality, Integrity, Availability*.

- **Confidencialidade:** somente pessoas ou sistemas autorizados podem acessar a informação. Controle de acesso e criptografia ajudam a protegê-la.
- **Integridade:** os dados permanecem corretos e não são alterados de forma indevida. Permissões adequadas, validações e registros de alterações contribuem para isso.
- **Disponibilidade:** sistemas e dados ficam acessíveis quando são necessários. Atualizações, monitoramento, redundância e backups testados ajudam a manter a disponibilidade.

Uma medida pode afetar mais de um objetivo. Por exemplo, um backup protegido ajuda na disponibilidade após uma falha e também preserva a integridade dos dados recuperados.

## Boas práticas

1. **Mantenha sistemas atualizados.** Aplique correções de segurança em um processo controlado e acompanhe avisos dos fornecedores.
2. **Use acesso mínimo necessário.** Conceda a cada pessoa e serviço somente as permissões de que precisam e remova acessos que não são mais utilizados.
3. **Proteja contas.** Use senhas únicas e fortes, armazene senhas com algoritmos próprios para hash, como PBKDF2, scrypt ou Argon2, e habilite autenticação multifator quando possível.
4. **Proteja dados e segredos.** Evite incluir senhas, tokens e chaves em código ou repositórios. Use armazenamento apropriado e criptografia quando necessária, inclusive durante a transmissão.
5. **Faça backups e teste a restauração.** Mantenha cópias protegidas e separadas do ambiente principal. Um backup só é útil se puder ser restaurado corretamente.
6. **Desative o que não é necessário.** Remova serviços, contas e componentes sem uso e limite a exposição dos que precisam permanecer ativos.
7. **Valide entradas e consultas.** Trate dados externos como não confiáveis e use consultas parametrizadas ao acessar bancos de dados.
8. **Monitore e registre.** Mantenha registros úteis, proteja-os contra alteração indevida e investigue atividades inesperadas, respeitando a privacidade.
9. **Prepare-se para incidentes.** Defina quem deve ser avisado, como conter o impacto e como recuperar os serviços. Revise o plano após testes ou incidentes.
10. **Teste somente com autorização.** Faça avaliações de segurança dentro de um escopo aprovado e priorize a correção dos problemas encontrados.

## Como aplicar

Ao avaliar um sistema, identifique os dados e serviços importantes, as ameaças plausíveis e as vulnerabilidades conhecidas. Estime o impacto, escolha medidas proporcionais e acompanhe se elas reduziram o risco. A segurança é um processo contínuo, não uma configuração feita uma única vez.
