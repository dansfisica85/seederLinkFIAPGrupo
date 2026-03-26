import os
import sys

# Ensure python-docx is available; if not, exit code 1 to install
try:
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("python-docx is not installed.", file=sys.stderr)
    sys.exit(1)

def set_abnt_style(doc):
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Arial'
    font.size = Pt(12)
    paragraph_format = style.paragraph_format
    paragraph_format.line_spacing = 1.5
    paragraph_format.space_after = Pt(0)
    paragraph_format.space_before = Pt(0)
    
    sections = doc.sections
    for section in sections:
        section.top_margin = Cm(3.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)

def add_title(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = True
    p.paragraph_format.space_after = Pt(12)

def add_heading(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    p.paragraph_format.space_after = Pt(12)

def add_paragraph(doc, text, justify=True, first_line_indent=Cm(1.25)):
    p = doc.add_paragraph(text)
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if first_line_indent:
        p.paragraph_format.first_line_indent = first_line_indent
    p.paragraph_format.space_after = Pt(12)

doc = Document()
set_abnt_style(doc)

# CAPA ABNT
add_title(doc, "CENTRO UNIVERSITÁRIO FIAP")
doc.add_paragraph("\n\n")
add_title(doc, "DAVI ANTONINO NUNES DA SILVA (RM 571722)\nMURILO\nNICOLAS\nMATHEUS\nISAAC")

doc.add_paragraph("\n\n\n\n\n")
add_title(doc, "ESCOPO DO PRODUTO: SEEDERLINK")
add_title(doc, "PROJETO CONTRA A FOME (ODS 2 DA ONU) - SPRINT 1")
doc.add_paragraph("\n\n\n\n\n")

p_right = doc.add_paragraph()
p_right.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run_right = p_right.add_run("Trabalho apresentado como requisito para a avaliação da Sprint 1 em Engenharia de Software no curso da FIAP, vinculado à Empresa PBL: The Future is Now.")
p_right.paragraph_format.left_indent = Cm(8)

# Adding leaders mention as reference
doc.add_paragraph("\nOrientação/Liderança: Thiago, Martins, Rodrigo, Paula e Camila.")

for _ in range(5):
    doc.add_paragraph("\n")

add_title(doc, "São Paulo\n2026")
doc.add_page_break()

# CONTEÚDO
add_heading(doc, "ESCOPO DO PRODUTO: SEEDERLINK")

add_heading(doc, "a) O Problema")
add_paragraph(doc, "O projeto SeederLink foi idealizado para enfrentar problemas nevrálgicos relacionados ao Objetivo de Desenvolvimento Sustentável (ODS) 2 da ONU – “Fome Zero e Agricultura Sustentável”, sobretudo visando as Metas 2.1 (acabar com a fome e garantir o acesso a alimentos seguros) e 2.3 (dobrar a produtividade agrícola e a renda de pequenos produtores familiares).")
add_paragraph(doc, "Hoje, o cenário agropecuário brasileiro lida com o encarecimento exponencial do crédito rural. O pequeno produtor familiar depara-se com juros proibitivos nas linhas de crédito livres dos bancos (frequentemente superiores a 15% ao ano) e com exigências burocráticas pesadas e falta de garantias exigidas pelas instituições tradicionais. Observa-se que apenas no último ano, milhares de fazendas de todos os portes ficaram sem acesso a crédito por burocracias ou bloqueios automáticos, ameaçando a viabilidade de safras futuras e aumentando o custo dos alimentos.")
add_paragraph(doc, "Enquanto a falta de empréstimos afoga o produtor rural em dívidas e baixa produtividade, existe ainda um subproblema: o altíssimo índice de desperdício em toda a cadeia de distribuição. Cerca de 20% da safra muitas vezes sequer sai do campo e perece por não atender rigorosos padrões estéticos mercadológicos. No fim da cadeia, temos cidadãos vulneráveis e entidades governamentais e de caridade lidando com recursos orçamentários limitados para alimentar as populações sob suas responsabilidades.")

add_heading(doc, "b) Público-Alvo")
add_paragraph(doc, "A plataforma atende especialmente as seguintes personas identificadas com diferentes dores que se complementam:")

add_heading(doc, "Persona 1: João Batista (Pequeno Agricultor)")
add_paragraph(doc, "Idade: 52 anos", first_line_indent=0)
add_paragraph(doc, "Perfil: Trabalha na terra desde jovem produzindo hortaliças e outros cultivos de pequenos portes. Conhece intimamente as plantas e os processos agrários, mas não dispõe de tecnologia ou entendimento financeiro avançado.", first_line_indent=0)
add_paragraph(doc, "Dores e Necessidades: Entra em ciclo de endividamento ano após ano devido à escalada na taxa Selic e inacessibilidade no Plano Safra. Sofre por não conseguir atingir um retorno aceitável no campo, enquanto joga toneladas da sua safra perfeitamente saudável no lixo porque os produtos têm manchas ou tamanhos que os supermercados rejeitam. Necessita de uma alternativa de microcrédito e escoamento comercial dos feios.", first_line_indent=0)

add_heading(doc, "Persona 2: Carlos Eduardo (Investidor de Impacto)")
add_paragraph(doc, "Idade: 34 anos", first_line_indent=0)
add_paragraph(doc, "Perfil: Analista de sistemas e trabalhador digital; acumulou uma reserva financeira saudável que busca investir em algo prático.", first_line_indent=0)
add_paragraph(doc, "Dores e Necessidades: Deseja fugir dos baixos rendimentos voláteis tradicionais e deseja aplicar diretamente na \"economia real\", ciente do local e utilidade de seus aportes. Procura visibilidade socioambiental e rendimentos justos em aplicações P2P landing desburocratizadas.", first_line_indent=0)

add_heading(doc, "Persona 3: Maria (Gestora Institucional)")
add_paragraph(doc, "Idade: 38 anos", first_line_indent=0)
add_paragraph(doc, "Perfil: Diretora de creche/instituição de assistência pública.", first_line_indent=0)
add_paragraph(doc, "Dores e Necessidades: Possui capital de merenda super estrito, não conseguindo suprir uma dieta rica em verduras frescas rotineiramente para as crianças da instituição. Necessita otimizar a rede de fornecimento de nutrientes por valores nulos ou baixos.", first_line_indent=0)

add_heading(doc, "c) A Solução")
add_paragraph(doc, "A plataforma de software “SeederLink” surge como um orquestrador no modelo de \"Crowdfarming\" de investimentos diretos para pequenos e médios agricultores. Eliminando do processo a figura institucional do banco - o qual aufere enormes ganhos nos altos spreads - possibilita conectar diretamente os \"Carduardos\" investidores com os \"Joões\" produtores.")
add_paragraph(doc, "Como o software agirá: O agricultor poderá solicitar investimentos na sua base local, indicando um projeto e o montante desejado. O capital é captado e distribuído a esse produtor por meio da arquitetura na nuvem do nosso provedor, tendo um simulador interativo na tela do investidor onde ele aponta valor investido e enxerga lucros em percentuais da safra colhida. APIs com dados de mercado garantem confiabilidade dos preços à vista associados ao Machine Learning que traça o perfil ótimo das transações.")
add_paragraph(doc, "E o principal pilar ESG do SeederLink com a ODS 2: O sistema emprega contratos interligados com doações de impacto de Fome Zero. Parte do custo dessa taxa ou empréstimo ao agricultor ocorre por contrapartida de fornecimento dos legumes \"feios\" (não vendidos na estante) entregues via pontes locais (milha-zero logística) à instituição da Maria, que se beneficiará de dezenas de quilos de comida sem destinação financeira.")
add_paragraph(doc, "Espera-se fornecer o sistema em Progressive Web App acessível desde dispositivos Offline ou por requisições de mensagens de texto SMS (para incluir aquele agricultor sem internet banda larga). Assim se desenvolve acesso, economia de circulação e zero desperdício no mesmo processo.")

file_path = r'C:\Users\davi.silva\OneDrive - Secretaria da Educação do Estado de São Paulo\Todos os arquivos\Área de Trabalho\SeederLink\DaviAntoninoNunesdaSilva_RM571722_fase2_PBL.docx'
doc.save(file_path)
print(f"Success: {file_path}")
