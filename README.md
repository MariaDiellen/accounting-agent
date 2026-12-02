# 🧾 accounting-agent

> Agente de contabilidade com IA, desenvolvido durante o curso. Organiza tarefas contábeis em agentes, ferramentas e habilidades reutilizáveis sobre modelos de linguagem (LLMs).

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

---

## 📌 Sobre o projeto

O **accounting-agent** é um projeto Python que reúne, em uma estrutura limpa e escalável, os componentes de um agente de IA aplicado à contabilidade:

- **LLM**: camada de acesso aos modelos de linguagem.
- **Agentes**: orquestram o raciocínio e decidem o que fazer.
- **Ferramentas (tools)**: funções que os agentes podem chamar (cálculos, leitura de dados, etc.).
- **Habilidades (skills)**: blocos reutilizáveis de conhecimento e instruções.

O projeto foi estruturado seguindo boas práticas desde o primeiro commit: ambiente virtual isolado, segredos fora do código, testes e documentação separados.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Para que serve |
| --- | --- |
| [Python 3.10+](https://www.python.org/) | Linguagem principal do projeto |
| [Google AI Studio (API Gemini)](https://aistudio.google.com/) | Acesso ao modelo de linguagem (LLM) |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Carrega as variáveis de ambiente do arquivo `.env` |
| [pytest](https://docs.pytest.org/) | Testes automatizados |
| [setuptools](https://setuptools.pypa.io/) + `pyproject.toml` | Empacotamento e gerenciamento das dependências |
| [Git](https://git-scm.com/) e [GitHub](https://github.com/) | Controle de versão e hospedagem do código |

## 🗂️ Estrutura do projeto

```
accounting-agent/
├── pyproject.toml            # metadados, dependências e configuração do projeto
├── README.md                 # este arquivo
├── LICENSE                   # licença MIT
├── .env.example              # modelo das variáveis de ambiente
├── .gitignore                # arquivos ignorados pelo Git (inclui .env)
├── src/accounting_agent/
│   ├── llm/                  # clientes e wrappers de modelos
│   ├── agents/               # definição dos agentes
│   ├── tools/                # ferramentas que os agentes usam
│   ├── skills/               # habilidades reutilizáveis
│   └── config.py             # configuração e variáveis de ambiente
├── tests/                    # testes automatizados
└── docs/                     # documentação adicional
```

## ✅ Pré-requisitos

- [Python](https://www.python.org/downloads/) 3.10 ou superior
- [Git](https://git-scm.com/)
- **Chave de API do Google**, obtida gratuitamente no [Google AI Studio](https://aistudio.google.com/apikey)

### Como obter a chave de API do Google

1. Acesse o [Google AI Studio](https://aistudio.google.com/apikey) e entre com sua conta Google.
2. Clique em **"Create API key"** (Criar chave de API).
3. Copie a chave gerada. Você vai colocá-la no arquivo `.env` (veja a seção de configuração).

> ⚠️ Nunca compartilhe sua chave nem a envie para o GitHub.

## 🚀 Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/MariaDiellen/accounting-agent.git
cd accounting-agent

# 2. Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Instale o projeto (modo editável, com dependências de desenvolvimento)
pip install -e ".[dev]"
```

## 🔐 Configuração

Os segredos **nunca** ficam no código. Copie o arquivo de exemplo e preencha com a sua chave de API do Google:

```bash
cp .env.example .env             # Windows: copy .env.example .env
```

Abra o `.env` e preencha as variáveis listadas em `.env.example`. O arquivo `.env` já está no `.gitignore`, então não será enviado ao GitHub.

## ▶️ Como usar

Em construção. Os exemplos de uso serão adicionados conforme os agentes forem implementados.

```python
# exemplo ilustrativo — ajuste conforme a implementação
from accounting_agent.config import ...
```

## 🧪 Testes

```bash
pytest
```

## 🛣️ Roadmap

- [x] Estrutura inicial do projeto
- [x] Configuração de ambiente (`.env.example`, `.gitignore`)
- [x] Licença MIT
- [ ] Cliente de LLM em `llm/`
- [ ] Primeiro agente em `agents/`
- [ ] Ferramentas contábeis em `tools/`
- [ ] Habilidades reutilizáveis em `skills/`
- [ ] Testes automatizados em `tests/`
- [ ] Documentação em `docs/`

## 🤝 Contribuindo

Sugestões e melhorias são bem-vindas!

1. Faça um fork do projeto
2. Crie uma branch: `git checkout -b minha-feature`
3. Faça o commit: `git commit -m "feat: minha feature"`
4. Envie para o GitHub: `git push origin minha-feature`
5. Abra um Pull Request

## 📄 Licença

Distribuído sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👩‍💻 Autora

**Maria Diellen**

[![GitHub](https://img.shields.io/badge/GitHub-MariaDiellen-181717?logo=github)](https://github.com/MariaDiellen)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-maria--diellen-0A66C2?logo=linkedin)](https://linkedin.com/in/maria-diellen)
