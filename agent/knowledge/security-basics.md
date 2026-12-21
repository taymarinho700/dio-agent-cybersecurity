# Fundamentos de Cibersegurança

Este arquivo reúne os conceitos básicos de segurança da informação que o DIO Agent utiliza para orientar análises defensivas e discussões de risco com estudantes.

## Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** Uma fraqueza ou falha em código, configuração, processo ou arquitetura que pode ser explorada (ex.: concatenar entrada do usuário em uma consulta SQL ou deixar portas administrativas abertas sem necessidade).
- **Ameaça:** Qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizado na internet varrendo portas expostas).
- **Risco:** A combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao sistema, aos dados ou ao negócio.

> Em resumo: uma vulnerabilidade sozinha não gera o mesmo risco em qualquer lugar. O risco depende da exposição (probabilidade) e do valor do que está protegido (impacto).

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança avalia quais pilares da tríade CIA são afetados:

- **Confidencialidade:** Garantir que informações e sistemas sejam acessados apenas por pessoas ou processos autorizados. *(Exemplos de controle: autenticação forte, criptografia, controle de acesso).*
- **Integridade:** Garantir que dados e configurações não sejam alterados, corrompidos ou destruídos de forma não autorizada. *(Exemplos de controle: validação de entrada, consultas parametrizadas, hashes, controle de versão).*
- **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando usuários autorizados precisarem deles. *(Exemplos de controle: backups, redundância, limites de requisição, monitoramento).*

## Boas Práticas Defensivas

- **Princípio do Menor Privilégio:** Conceder a usuários, contas de serviço e aplicações apenas as permissões mínimas necessárias para cumprir sua função.
- **Nunca confiar em entradas do usuário:** Toda entrada externa deve ser validada e tratada com segurança; em bancos de dados, use sempre **consultas parametrizadas** (*prepared statements*) em vez de concatenação de strings.
- **Redução da superfície de ataque (Hardening):** Desativar serviços desnecessários, manter o sistema atualizado, restringir portas no firewall e proteger acessos remotos (ex.: SSH com chave criptográfica e sem login direto como `root`).
- **Defesa em profundidade:** Não depender de uma única barreira. Combinar controles de rede, aplicação, autenticação e logs de monitoramento.
- **Ética e laboratório:** Testes de segurança e análise de vulnerabilidades devem ser realizados exclusivamente em códigos e ambientes próprios ou expressamente autorizados.
