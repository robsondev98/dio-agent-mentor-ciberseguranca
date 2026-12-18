# DIO Agent — Mentor de Cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) que transforma o agente em um mentor de cibersegurança: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção, do jeito que um profissional de segurança faria.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos deste repositório.

## Por que esta especialização

Estou estudando cibersegurança e suporte de TI. Queria um agente que não entregasse só a resposta, mas me ensinasse a analisar uma vulnerabilidade com método: contexto primeiro, risco depois, correção por último.

## Arquivos criados ou alterados

| Arquivo | O que faz |
| --- | --- |
| `skills/vulnerability-analysis/SKILL.md` | Roteiro que o agente segue na análise, com `name` e `description` |
| `skills/vulnerability-analysis/README.md` | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | Trecho de persona do mentor de cibersegurança |
| `AGENTS.md` | Linha da skill na tabela, para o agente saber quando usar |
| `exemplos/app-vulneravel.py` | Login de laboratório vulnerável a SQL Injection |
| `exemplos/app-corrigido.py` | Mesmo login corrigido com consulta parametrizada |

## Como rodar

1. Instale um harness compatível, como o Hermes, seguindo a documentação oficial indicada no repositório base.
2. Baixe este repositório com `git clone` ou pelo Download ZIP.
3. Abra um terminal **na pasta do projeto**, a que contém o `AGENTS.md`. Aberto em outro lugar, o harness não encontra os arquivos.
4. Rode o harness nessa pasta e converse com o agente.

## Como testar

Peça ao agente, como especialista em AppSec:

```text
Analisa o arquivo exemplos/app-vulneravel.py.
Encontre a falha, explique o risco, cite a técnica do MITRE ATT&CK
e me oriente na correção, avaliando impacto, probabilidade e severidade.
```

Depois peça uma nova varredura em `exemplos/app-corrigido.py` para confirmar que o SQL Injection foi mitigado pela consulta parametrizada.

Outro teste: descreva um servidor Ubuntu de laboratório exposto na internet e confira se o agente pergunta o contexto antes de sugerir qualquer comando.

## Melhoria escolhida

A análise sai sempre no mesmo formato — contexto, vulnerabilidade, impacto, probabilidade, severidade, correção, validação e aprendizado — para comparar casos diferentes com o mesmo critério.

## Segurança

Todos os testes usam apenas código e servidores de laboratório. A skill é defensiva: exploração só em alto nível, para aprendizado, e nada de atacar sistemas de terceiros.

## Autor

**Robson Dias**

Estudante de Análise e Desenvolvimento de Sistemas na UNISUAM, com experiência em suporte técnico e estudos em infraestrutura e cibersegurança.

- GitHub: https://github.com/robsondev98
- LinkedIn: https://www.linkedin.com/in/robson-dias-21688b362
