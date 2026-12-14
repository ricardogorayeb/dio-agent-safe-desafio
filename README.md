# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz uma análise defensiva de segurança coletando contexto e avaliando risco | "Subi um servidor Ubuntu na internet e acho que ele está vulnerável." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero analisar a segurança de um ambiente ou código de estudo.
- Sistema ou código analisado: [ex: servidor Ubuntu, aplicação Python de login]
- Tipo de ambiente: [laboratório próprio / produção com autorização]
- Tecnologia envolvida: [ex: Apache na porta 443, SQLite]
- Comportamento observado: [ex: instalação padrão recém-subida, dúvida sobre SQL Injection]
```

---

## 🛡️ Especialização em Cibersegurança

Esta especialização foi criada para ensinar a pensar como um profissional de segurança da informação, instruindo o estudante sobre como agir durante uma análise defensiva — coletando o contexto do ambiente antes de sugerir qualquer comando ou correção.

### Arquivos criados e alterados

- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) e [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md): roteiro passo a passo da skill e documentação de leitura humana.
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md): base conceitual com vulnerabilidade, ameaça, risco, Tríade CID, Matriz de Risco 3x3 e boas práticas defensivas.
- [`agent/persona.md`](agent/persona.md) e [`AGENTS.md`](AGENTS.md): inclusão do valor de responsabilidade ética/defensiva e registro da nova skill e base de conhecimento.
- [`agent/app.py`](agent/app.py) e [`tests/test_app.py`](tests/test_app.py): laboratório prático de mitigação de SQL Injection e proteção de credenciais (rode os testes com `python3 -m unittest discover -s tests -v`).

### Como rodar e melhorias implementadas

Para executar o agente especializado, abra a pasta raiz deste repositório em um harness compatível com o padrão `AGENTS.md` (como **Google Antigravity** ou **Hermes**, rodando o comando a partir da raiz do projeto).

As melhorias implementadas foram:
- **Correção do código [`agent/app.py`](agent/app.py)** para eliminar a possibilidade de SQL Injection (usando consultas parametrizadas, além de hash `PBKDF2-SHA256` e testes automatizados em [`tests/test_app.py`](tests/test_app.py));
- **Adição de Matriz de Impacto, Probabilidade e Severidade** em [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) com saída padronizada na skill para comparar casos.

### Evidências e testes práticos

**1. Coleta de contexto passo a passo (uma pergunta por vez antes de sugerir comandos):**

![Coleta inicial de contexto pelo agente](docs/tela1.png)

**2. Fechamento do cenário e explicação conceitual com Tríade CID:**

![Fechamento do contexto e explicação da falha](docs/tela2.png)

**3. Investigação guiada e recomendações defensivas:**

![Como profissionais investigam e melhorias recomendadas](docs/tela3.png)

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-safe-desafio/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── app.py               Código de laboratório (login com SQL parametrizado e PBKDF2)
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e fundamentos de segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Nova skill de análise defensiva de vulnerabilidades
├── tests/
│   └── test_app.py          Testes automatizados de autenticação e mitigação de SQLi
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    ├── tela1.png            Print da coleta inicial de contexto
    ├── tela2.png            Print do conceito e Tríade CID
    └── tela3.png            Print da investigação e melhorias defensivas
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
