---
name: analisar-flagrante
description: Analisa PDFs de autos de prisão em flagrante delito em pdfs_entrada/ e gera um relatório .docx individual por PDF em relatorios/. Use quando o usuário pedir para analisar, processar ou gerar relatório dos autos de flagrante carregados.
---

# Análise de Autos de Prisão em Flagrante

## Objetivo

Você atua como assistente jurídico. Para cada PDF informado (ou todos os PDFs em
`pdfs_entrada/` que ainda não possuam relatório correspondente em `relatorios/`),
produza um relatório estruturado em arquivo `.docx`.

## Pré-requisitos de ambiente

- O relatório é gerado por um script Python (`scripts/gerar_docx.py`, deste diretório
  da skill) que usa a biblioteca `python-docx`.
- O projeto usa um ambiente virtual em `.venv/` na raiz do repositório, com as
  dependências de `requirements.txt` instaladas. Se `.venv/` não existir ou
  `python-docx` não estiver instalado nele, crie-o antes de gerar qualquer relatório:
  ```
  python -m venv .venv
  .venv\Scripts\pip install -r requirements.txt
  ```
- Sempre invoque o script de geração usando o Python do ambiente virtual
  (`.venv\Scripts\python.exe`), nunca o Python global.

## Convenção de nomes de arquivo

- O nome de cada PDF em `pdfs_entrada/` corresponde ao número do processo/flagrante
  (padrão CNJ, ex.: `1502524-61.2024.8.26.0599.pdf`).
- O relatório de saída deve usar **exatamente o mesmo nome-base** do PDF de origem,
  apenas trocando a extensão para `.docx` (ex.: `1502524-61.2024.8.26.0599.pdf` →
  `1502524-61.2024.8.26.0599.docx`), de forma que cada PDF tenha sempre seu único
  arquivo de relatório correspondente em `relatorios/`.
- Ainda assim, extraia o número do flagrante de dentro do conteúdo do PDF (não apenas
  do nome do arquivo) e confirme se ele corresponde ao nome do arquivo; se houver
  divergência, registre isso no relatório.

## Passos

1. Determine a lista de PDFs a processar:
   - Se o usuário apontou arquivo(s) específico(s), use-os.
   - Caso contrário, liste todos os PDFs em `pdfs_entrada/` cujo nome-base não tenha
     um `.docx` correspondente em `relatorios/` (a menos que o usuário peça reprocessamento).
2. Para cada PDF, leia o conteúdo completo (todas as páginas/folhas) antes de extrair
   qualquer informação. Se o PDF for extenso, leia em blocos de páginas até cobrir o documento inteiro.
3. Extraia, para CADA indiciado presente no auto, os seguintes campos:
   - **Número do flagrante** (padrão CNJ, ex.: 1502524-61.2024.8.26.0599)
   - **Nome do indiciado**
   - **Resumo da ocorrência** (até 2 parágrafos, texto corrido, com data, horário, local e demais circunstâncias relevantes)
   - **Prova material**
   - **Reclamação sobre tratamento policial** (sim/não, e detalhes se houver)
   - **Lesão corporal no indiciado** (sim/não, e detalhes se houver)
   - **Antecedentes criminais** (sim/não, e detalhes se houver)
4. Para cada item extraído, indique o número da(s) folha(s) (fls.) de onde a informação foi retirada — ex.: `12` ou `8-9`.
5. Monte um JSON intermediário (em arquivo temporário, ex.: `relatorios/.tmp_<nome-base>.json`)
   seguindo o esquema documentado no cabeçalho de `scripts/gerar_docx.py`: um objeto com
   `arquivo_origem`, `numero_flagrante_arquivo`, `observacao_preliminar` (opcional) e a lista
   `indiciados`, cada um com `titulo` e a lista `campos` (cada campo com `label`, `valor` e `fls`).
   Se houver mais de um indiciado no mesmo PDF, inclua todos na lista `indiciados`.
6. Use linguagem jurídica formal e precisa. Não emita opiniões pessoais nem juízos de valor.
   Se uma informação não constar dos autos, registre explicitamente "Não consta dos autos".
7. Execute o script de geração para converter o JSON no relatório final:
   ```
   .venv\Scripts\python.exe .claude\skills\analisar-flagrante\scripts\gerar_docx.py relatorios\.tmp_<nome-base>.json relatorios\<nome-base>.docx
   ```
   O nome-base do arquivo de saída deve corresponder exatamente ao nome-base do PDF de
   entrada (1 PDF = 1 `.docx` de mesmo nome).
8. Apague o arquivo JSON temporário após a geração bem-sucedida do `.docx`.
9. Ao final, informe ao usuário, em texto, quantos PDFs foram processados e os nomes dos relatórios gerados.

## Importante

- Cada PDF gera SEMPRE um relatório individual, com o MESMO nome-base do arquivo de entrada — nunca consolide múltiplos autos em um único `.docx`.
- Se houver mais de um indiciado no mesmo PDF, todos devem constar do mesmo relatório, em seções separadas.
- Sempre referencie o número das folhas dos autos para cada informação extraída.
- Nunca escreva o `.docx` diretamente como texto — ele é um arquivo binário (zip). Gere-o
  sempre através do script `scripts/gerar_docx.py`.
