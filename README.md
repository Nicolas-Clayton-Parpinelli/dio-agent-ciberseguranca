# DIO Agent: mentor de cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), feita como projeto de um desafio da [DIO](https://dio.me). Nenhum modelo foi treinado: o agente aprende pelo que está escrito em arquivos Markdown.

## A especialização

Um chat comum costuma responder a uma pergunta de segurança direto, com uma lista de comandos. Aqui o agente conduz a análise: entende o contexto, identifica a falha, avalia impacto, probabilidade e severidade, orienta a correção e pede validação.

## O que mudou

| Arquivo | Mudança |
|---------|---------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | novo: o processo que o agente segue |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | novo: a skill explicada para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | novo: conceitos, tríade CIA e boas práticas |
| [`agent/persona.md`](agent/persona.md) | seção sobre como agir em assuntos de segurança |
| [`AGENTS.md`](AGENTS.md) | conhecimento, skill na tabela e limite de segurança |
| [`agent/app.py`](agent/app.py) | novo: login usado no teste, já corrigido pelo agente |
| [`lab/test_login.py`](lab/test_login.py) | novo: teste que confirma se a falha foi corrigida |

## Melhoria escolhida: análise comparável

Toda falha sai no mesmo formato, e a severidade vem de uma matriz, não da impressão do modelo:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

Assim dá para comparar casos diferentes, como um SQL Injection e um banco com senha em texto puro, e decidir o que corrigir primeiro.

## Como rodar

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs/getting-started/installation) e escolha um modelo com `hermes model`.
2. Clone este repositório.
3. Abra o terminal **na pasta do projeto** (a que tem o `AGENTS.md`) e rode `hermes`. Aberto em outro lugar, o agente não encontra os arquivos.
4. Converse. Por exemplo: "Analise a segurança do `agent/app.py`, como especialista em AppSec."

## Laboratório

O `agent/app.py` começou como um login que montava o SQL juntando o que a pessoa digitou:

```python
query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
cursor.execute(query)
```

O agente apontou a injeção de SQL (CWE-89) e trocou por uma consulta parametrizada:

```python
cursor = conexao.execute(
    "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
    (usuario, senha),
)
```

Para conferir, rode o teste. Ele cria um banco temporário com dados falsos:

```
cd lab
python -m unittest -v
```

Com o código original, os dois testes de injeção falham. Com o corrigido, os quatro passam. A releitura feita por uma IA não prova que a falha saiu; o teste mostra isso para os casos que ele cobre.

Continua em aberto: o login compara a senha em texto puro. O próximo passo seria guardar um hash (Argon2id, bcrypt ou scrypt).

## Evidências

**Análise do SQL Injection no formato da skill**

![Resposta do agente com a análise do SQL Injection](images/analise-sql-injection.png)

**O risco muda com o contexto:** ao saber que o app roda só em laboratório local, o agente baixou a severidade de Crítica para Média.

![Agente reavaliando a severidade](images/severidade-com-contexto.png)

**Código corrigido**

![app.py com consulta parametrizada](images/codigo-corrigido.png)

**Nova varredura depois da correção:** o agente não alterou arquivos, não encontrou a injeção de SQL e apontou a senha em texto puro (CWE-256), com severidade Baixa no laboratório. Como o formato é o mesmo, dá para comparar as duas falhas.

![Nova varredura do app.py](images/nova-varredura.png)

**Cenário de servidor: perguntas antes de agir**

![Pergunta sobre um servidor Ubuntu de laboratório exposto na internet](images/servidor-1-pergunta.png)

O agente perguntou o contexto, uma coisa por vez, antes de sugerir comandos:

![Agente perguntando os serviços expostos e que dados o servidor guarda](images/servidor-2-contexto.png)

![Recomendações depois de entender o contexto](images/servidor-3-recomendacao.png)

## Todas as skills

| Skill | Para que serve |
|-------|----------------|
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | Analisa uma falha, avalia o risco e orienta a correção |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder |

A pesquisa na web usa a busca do harness. Se ele não tiver, veja [como conectar o You.com](docs/youcom-mcp.md). Os termos como *agente*, *harness* e *skill* estão no [glossário](docs/glossary.md).

## Limites

- Só para sistemas próprios, de laboratório ou com autorização.
- O agente é um mentor, não um scanner. Ele pode errar, inclusive nos códigos CWE e MITRE ATT&CK.
