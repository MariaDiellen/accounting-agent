# accounting-agent

Agente de contabilidade com IA, desenvolvido durante o curso.

## Estrutura

```
accounting-agent/
├── pyproject.toml
├── README.md
├── .env.example
├── src/accounting_agent/
│   ├── llm/        # clientes e wrappers de modelos
│   ├── agents/     # definição dos agentes
│   ├── tools/      # ferramentas que os agentes usam
│   ├── skills/     # habilidades reutilizáveis
│   └── config.py   # configuração e variáveis de ambiente
├── tests/
└── docs/
```

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env             # preencha com suas chaves
pytest
```

## Boas práticas do projeto

1. Um ambiente virtual por projeto.
2. Segredos fora do código: `.env` está no `.gitignore`.
3. Git desde o primeiro commit.
4. Repositório no GitHub.
5. Licença MIT.
