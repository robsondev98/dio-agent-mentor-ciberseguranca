# Fundamentos de segurança

Arquivo de conhecimento do agente para análises de vulnerabilidade.

## Conceitos principais

| Conceito | Significado |
| --- | --- |
| Vulnerabilidade | Falha ou fraqueza que pode ser explorada |
| Ameaça | Quem ou o que pode explorar a falha |
| Risco | Combinação da probabilidade de exploração com o impacto |
| Impacto | Dano causado se a falha for explorada |
| Severidade | Classificação final do risco, de baixa a crítica |

## Tríade CIA

- **Confidencialidade:** só quem tem permissão acessa a informação. Exemplo de quebra: vazamento de senhas.
- **Integridade:** a informação não é alterada sem autorização. Exemplo de quebra: modificar um registro no banco de dados.
- **Disponibilidade:** o sistema continua acessível para quem precisa. Exemplo de quebra: serviço fora do ar por ataque ou falha.

Toda análise deve dizer qual parte da tríade é afetada.

## Vulnerabilidades comuns para estudo

- **SQL Injection:** entrada do usuário entra direto na consulta ao banco. Correção: consulta parametrizada.
- **Senha fraca ou padrão:** facilita força bruta e password spraying. Correção: senha forte, MFA e limite de tentativas.
- **Serviço exposto sem necessidade:** aumenta a superfície de ataque. Correção: fechar portas e restringir acesso.
- **Permissão excessiva:** usuário ou programa pode mais do que precisa. Correção: princípio do menor privilégio.
- **Falta de atualização:** falhas conhecidas continuam abertas. Correção: atualizar sistema e programas.
- **Entrada sem validação:** dados inesperados quebram ou manipulam o sistema. Correção: validar tipo, tamanho e formato.

## Boas práticas

1. Nunca confiar em dado que vem do usuário.
2. Usar consulta parametrizada em banco de dados.
3. Aplicar o menor privilégio possível.
4. Ativar autenticação multifator (MFA).
5. Manter sistema e programas atualizados.
6. Fazer backup regular e isolado.
7. Registrar logs e revisar acessos.
8. Testar apenas em laboratório próprio e controlado.

## Como avaliar severidade

- **Impacto alto + probabilidade alta:** severidade crítica.
- **Impacto alto + probabilidade baixa:** severidade média ou alta, dependendo do contexto.
- **Impacto baixo + probabilidade alta:** severidade média.
- **Impacto baixo + probabilidade baixa:** severidade baixa.

Contexto muda tudo: a mesma falha em laboratório isolado e em sistema exposto na internet não tem o mesmo risco.
