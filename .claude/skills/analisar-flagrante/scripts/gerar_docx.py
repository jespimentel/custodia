"""Gera o relatório de análise de auto de prisão em flagrante em formato .docx.

Uso:
    python gerar_docx.py <entrada.json> <saida.docx>

O JSON de entrada deve seguir o esquema:
{
  "arquivo_origem": "1502524-61.2024.8.26.0599.pdf",
  "numero_flagrante_arquivo": "1502524-61.2024.8.26.0599",
  "observacao_preliminar": "texto opcional",
  "indiciados": [
    {
      "titulo": "INDICIADO 1: NOME COMPLETO",
      "campos": [
        {"label": "Número do flagrante", "valor": "...", "fls": "1"},
        {"label": "Nome do indiciado", "valor": "...", "fls": "1"},
        {"label": "Resumo da ocorrência", "valor": "...", "fls": "1-2"},
        {"label": "Prova material", "valor": "...", "fls": "3"},
        {"label": "Reclamação sobre tratamento policial", "valor": "...", "fls": "2"},
        {"label": "Lesão corporal", "valor": "...", "fls": "4"},
        {"label": "Antecedentes criminais", "valor": "...", "fls": "5"}
      ]
    }
  ]
}
"""

import json
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

FONTE = "Times New Roman"
TAMANHO_FONTE = Pt(12)
COR_PRETA = RGBColor(0, 0, 0)
ESPACAMENTO_DEPOIS = Pt(6)


def _aplicar_fonte_run(run):
    run.font.name = FONTE
    run.font.size = TAMANHO_FONTE
    run.font.color.rgb = COR_PRETA
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = rPr.makeelement(qn("w:rFonts"), {})
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), FONTE)


def _formatar_paragrafo(paragrafo, negrito_total=False):
    paragrafo.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragrafo.paragraph_format.space_after = ESPACAMENTO_DEPOIS
    for run in paragrafo.runs:
        _aplicar_fonte_run(run)
        if negrito_total:
            run.bold = True
    return paragrafo


def montar_documento(dados: dict) -> Document:
    doc = Document()

    estilo_normal = doc.styles["Normal"]
    estilo_normal.font.name = FONTE
    estilo_normal.font.size = TAMANHO_FONTE
    estilo_normal.font.color.rgb = COR_PRETA

    titulo = doc.add_paragraph()
    run_titulo = titulo.add_run(
        "RELATÓRIO DE ANÁLISE DE AUTO DE PRISÃO EM FLAGRANTE DELITO"
    )
    run_titulo.bold = True
    _formatar_paragrafo(titulo, negrito_total=True)

    _formatar_paragrafo(
        doc.add_paragraph(f"Arquivo de origem: {dados['arquivo_origem']}")
    )
    _formatar_paragrafo(
        doc.add_paragraph(
            f"Número do flagrante (nome do arquivo): {dados['numero_flagrante_arquivo']}"
        )
    )

    observacao = dados.get("observacao_preliminar")
    if observacao:
        _formatar_paragrafo(doc.add_paragraph(observacao))

    for indiciado in dados.get("indiciados", []):
        cabecalho = doc.add_paragraph()
        run_cabecalho = cabecalho.add_run(indiciado["titulo"])
        run_cabecalho.bold = True
        _formatar_paragrafo(cabecalho, negrito_total=True)

        for campo in indiciado.get("campos", []):
            label = campo["label"]
            valor = campo["valor"]
            fls = campo.get("fls", "")
            sufixo_fls = f" (fls. {fls})" if fls else ""

            paragrafo = doc.add_paragraph()
            run_label = paragrafo.add_run(f"{label}: ")
            run_label.bold = True
            paragrafo.add_run(f"{valor}{sufixo_fls}")
            _formatar_paragrafo(paragrafo)

    return doc


def main() -> None:
    if len(sys.argv) != 3:
        print("Uso: python gerar_docx.py <entrada.json> <saida.docx>")
        sys.exit(1)

    caminho_json, caminho_docx = sys.argv[1], sys.argv[2]

    with open(caminho_json, "r", encoding="utf-8") as f:
        dados = json.load(f)

    doc = montar_documento(dados)
    doc.save(caminho_docx)
    print(f"Relatório gerado em: {caminho_docx}")


if __name__ == "__main__":
    main()
