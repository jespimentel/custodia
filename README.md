# Custódia

Análise automatizada para fins didáticos de APFD usando o Claude Code.


## Configuração

Crie o ambiente virtual e instale as dependências:

```
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

## Como usar

1. Coloque os PDFs dos autos de prisão em flagrante na pasta `pdfs_entrada/`.
   O nome do arquivo deve ser o número do processo (ex.: `1502524-61.2024.8.26.0599.pdf`).
2. No Claude Code, peça para analisar os flagrantes (ex.: "analise os flagrantes carregados em pdfs_entrada").
   Isso aciona a skill `analisar-flagrante`.
3. Os relatórios `.docx` gerados aparecerão em `relatorios/`, um por PDF, com o mesmo nome do arquivo de origem.

PDFs e relatórios não são versionados no Git (veja `.gitignore`).
