import os
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING

def set_style(doc):
    # Margens
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3)
        section.left_margin = Cm(3)
        section.bottom_margin = Cm(2)
        section.right_margin = Cm(2)
        
    # Estilo Normal
    style = doc.styles['Normal']
    style.font.name = 'Arial'
    style.font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing = 1.5
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

def add_titulo(doc, texto, page_break=True):
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(texto)
    r.bold = True
    r.font.size = Pt(12)

def add_paragrafo(doc, texto, indent=True):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    p.add_run(texto)

def add_citacao(doc, texto):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(4)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(texto)
    r.font.size = Pt(10)

def main():
    doc = Document()
    set_style(doc)

    # ==========================
    # CAPA
    # ==========================
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("FIAP\nFACULDADE DE INFORMÁTICA E ADMINISTRAÇÃO PAULISTA\n\nEngenharia de Software — 1º Ano")
    r.bold = True

    for _ in range(5):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("SEEDERLINK\nPlataforma Digital de Microcrédito Agrícola e Combate ao Desperdício\nde Alimentos à Luz do ODS 2 da Agenda 2030 da ONU\n\nEscopo do Produto — Sprint 1")
    r.bold = True
    r.font.size = Pt(14)

    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf = p.paragraph_format
    pf.left_indent = Cm(8)  # Recuo da equipe a direita
    r = p.add_run("Equipe:\nDavi Antonino Nunes da Silva - RM 571722\nMurilo Santini Chequer - RM 550198\nJohn Nicholas Fialho Silva - RM 572119\nMatheus Rissato Crispim - RM 571038\nIsaac Nilton Alvarenga da Silva - RM 573766\n\nTurma: 1 ES\nEmpresa simulada: The Future is Now")

    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("São Paulo — 2026")
    r.bold = True

    # ==========================
    # RESUMO
    # ==========================
    add_titulo(doc, "RESUMO")
    add_paragrafo(doc, "O presente documento constitui o portfólio oficial da Sprint 1 do projeto SeederLink, desenvolvido no âmbito da disciplina de Engenharia de Software do Centro Universitário FIAP, sob a metodologia pedagógica de Problem-Based Learning (PBL). O projeto insere-se no desafio \"Contra a Fome\", proposto pela empresa simulada The Future is Now em articulação com o Objetivo de Desenvolvimento Sustentável 2 (ODS 2) da Organização das Nações Unidas — Fome Zero e Agricultura Sustentável.")
    add_paragrafo(doc, "A solução proposta consiste em uma plataforma digital inovadora que opera como ponte direta entre pequenos agricultores familiares e investidores de impacto, viabilizando o acesso a microcrédito com juros justos e, simultaneamente, combatendo o desperdício de alimentos por meio de cláusulas contratuais inteligentes que destinam insumos excedentes a instituições assistenciais, creches e bancos de alimentos. O escopo abrange a análise do problema da insegurança alimentar no Brasil com base em dados do IBGE (PNAD Contínua / EBIA 2024), a identificação de personas representativas do público-alvo, a definição arquitetural do Produto Mínimo Viável (MVP) e o alinhamento estratégico com as Metas 2.1 e 2.3 da ODS 2.")
    doc.add_paragraph()
    p = doc.add_paragraph()
    r = p.add_run("Palavras-chave: ")
    r.bold = True
    p.add_run("Insegurança Alimentar; ODS 2; Microcrédito Agrícola; Agricultura Familiar; Plataforma Digital; Combate ao Desperdício.")

    # ==========================
    # SUMÁRIO
    # ==========================
    add_titulo(doc, "SUMÁRIO")
    sumario_text = """1    INTRODUÇÃO
2    JUSTIFICATIVA
3    DELIMITAÇÃO DO PROBLEMA
4    OBJETIVO
  4.1  Objetivo Geral
  4.2  Objetivos Específicos
5    REFERENCIAL TEÓRICO
  5.1  A Insegurança Alimentar no Brasil (2024–2025)
  5.2  A Agenda 2030 e o ODS 2
  5.3  A Crise do Crédito Rural e seus Reflexos na Produção Familiar
  5.4  Barreiras Estruturais ao Pequeno Produtor
6    METODOLOGIA
  6.1  O Ecossistema de Inovação e o Modelo Pedagógico FIAP
  6.2  Escopo do Produto: Sprint 1
  6.3  Análise de Stakeholders: Personas e Necessidades
  6.4  Arquitetura da Solução
  6.5  Modelo de Negócio e Economia Circular
  6.6  Planejamento da Equipe
7    RESULTADOS E DISCUSSÃO
  7.1  Gestão Logística e Economia Circular na Agricultura Familiar
  7.2  Inclusão Digital no Campo
  7.3  Indicadores de Sustentabilidade e Impacto
8    CONCLUSÃO E CRONOGRAMA DE EVOLUÇÃO
     REFERÊNCIAS BIBLIOGRÁFICAS"""
    p = doc.add_paragraph(sumario_text)
    p.paragraph_format.line_spacing = 1.5

    # ==========================
    # LISTA DE TABELAS
    # ==========================
    add_titulo(doc, "LISTA DE TABELAS")
    doc.add_paragraph("Tabela 1 — Indicadores de Segurança Alimentar (EBIA/IBGE), 2023–2024\nTabela 2 — Arquitetura Tecnológica do SeederLink")

    # ==========================
    # 1 INTRODUÇÃO
    # ==========================
    add_titulo(doc, "1 INTRODUÇÃO")
    add_paragrafo(doc, "A problemática da fome e da má-nutrição permanece como um dos desafios mais persistentes da civilização contemporânea, exigindo abordagens que transcendam a assistência social básica e integrem soluções tecnológicas de alta eficiência. No Brasil, o cenário da insegurança alimentar apresenta flutuações significativas na última década, influenciadas por variáveis macroeconômicas, políticas públicas e desastres climáticos. O Objetivo de Desenvolvimento Sustentável 2 (ODS 2) da Organização das Nações Unidas estabelece, entre suas metas prioritárias, a erradicação da fome, a garantia da segurança alimentar, a melhoria da nutrição e a promoção da agricultura sustentável até 2030 (NAÇÕES UNIDAS, 2015).")
    add_paragrafo(doc, "No contexto do desafio pedagógico \"Contra a Fome\", proposto na disciplina de Engenharia de Software da FIAP sob a coordenação da empresa simulada The Future is Now, este documento apresenta o escopo do produto SeederLink — plataforma digital projetada para atuar na interseção entre a abundância de produção agrícola e a precariedade do acesso nutricional em bolsões de vulnerabilidade social. O projeto é desenvolvido sob a liderança dos profissionais da The Future is Now: Thiago (líder, Engenharia de Software), Martins (Gestão de Projetos e BI/BA), Rodrigo (Security e ERPs), Paula (doutora em Engenharia de TI, especialista em Indústria 4.0 e Sociedade 5.0) e Camila (Gestão e Administração de Pessoas).")
    add_paragrafo(doc, "A análise inicial conduzida nesta Sprint 1 revela que o desperdício de alimentos perecíveis em pequenas e médias propriedades rurais não decorre da falta de demanda, mas sim de uma falha crítica na infraestrutura de comunicação, logística de última milha e, sobretudo, no acesso ao crédito rural. Enquanto toneladas de hortaliças são descartadas por falta de escoamento imediato, instituições assistenciais e redes de ensino municipal enfrentam dificuldades orçamentárias para garantir dietas ricas em alimentos frescos e nutritivos. Paralelamente, o custo elevado do crédito rural — com juros livres próximos de 15% ao ano — inviabiliza investimentos produtivos por parte dos agricultores familiares, criando um ciclo de prejuízo financeiro e desperdício ambiental.")
    add_paragrafo(doc, "A proposta do SeederLink é, portanto, atuar como um orquestrador digital que conecta diretamente investidores de impacto a pequenos produtores rurais, viabilizando microcrédito acessível e, como contrapartida contratual, destinando alimentos excedentes a instituições sociais — combatendo simultaneamente a fome e o desperdício.")

    # ==========================
    # 2 JUSTIFICATIVA
    # ==========================
    add_titulo(doc, "2 JUSTIFICATIVA")
    add_paragrafo(doc, "A construção do projeto SeederLink justifica-se pela convergência de três fatores críticos que, isoladamente, já representariam desafios significativos, mas cuja combinação gera um cenário de urgência social e oportunidade tecnológica.")
    add_paragrafo(doc, "Em primeiro lugar, a persistência da insegurança alimentar. Embora o Brasil tenha alcançado em 2024 o menor patamar de fome de sua série histórica — com a insegurança alimentar grave caindo de 4,1% para 3,2% dos domicílios —, ainda existem aproximadamente 18,9 milhões de famílias enfrentando algum grau de insegurança alimentar, o que corresponde a quase um quarto dos lares brasileiros (IBGE, 2025). A saída oficial do Mapa da Fome da FAO/ONU em 2024 é um marco, porém a fragilidade dessas conquistas foi demonstrada pelo ressurgimento de indicadores negativos entre 2018 e 2022, evidenciando que a segurança alimentar demanda não apenas políticas públicas, mas infraestruturas tecnológicas resilientes que impeçam retrocessos.")
    add_paragrafo(doc, "Em segundo lugar, a crise do crédito rural. O Plano Safra 2025/2026 anunciou volume recorde de R$ 516,2 bilhões para o setor agropecuário. No entanto, apenas 34% desse montante (R$ 174,6 bilhões) conta com juros equalizados pelo governo; os demais 66% provêm de recursos livres com taxas próximas de 15% ao ano (BRAZIL ECONOMY, 2026). Na prática, o custo do dinheiro para o custeio da produção saltou de aproximadamente 12% para 14% ao ano em apenas uma safra. Para o pequeno agricultor familiar, cujas margens de lucro são estreitas, esse cenário torna o financiamento proibitivo. Somente no último mês, 41 mil fazendas de grande porte ficaram sem crédito por atrasos burocráticos de bancos, demonstrando que o problema é sistêmico e afeta toda a cadeia produtiva.")
    add_paragrafo(doc, "Em terceiro lugar, o desperdício estrutural. Estima-se que parcela considerável da produção de pequenos agricultores familiares não alcance o mercado consumidor devido a barreiras de informação, transporte e, sobretudo, ao padrão estético exigido pelos grandes supermercados — alimentos perfeitamente nutritivos, porém com imperfeições visuais mínimas, são descartados sem destinação alternativa. Esse desperdício gera prejuízo ao produtor, emissões de metano pela decomposição orgânica e privação nutricional às populações vulneráveis.")
    add_paragrafo(doc, "O projeto SeederLink foca primariamente nas Metas 2.1 e 2.3 da ODS 2 da ONU. A Meta 2.1 estipula o acesso universal a alimentos seguros e nutritivos até 2030. A Meta 2.3 visa dobrar a produtividade agrícola e a renda dos pequenos produtores. A falta de logística inteligente e de conexão direta entre financiadores, produtores e consumidores finais é a raiz dessa dor. A plataforma proposta busca operacionalizar essas metas por meio da otimização de recursos já existentes na cadeia produtiva, inserindo tecnologia como catalisador para a eficiência que as políticas públicas, isoladamente, nem sempre conseguem atingir no nível micro-logístico.")

    # ==========================
    # 3 DELIMITAÇÃO DO PROBLEMA
    # ==========================
    add_titulo(doc, "3 DELIMITAÇÃO DO PROBLEMA")
    add_paragrafo(doc, "O problema central que o SeederLink se propõe a resolver consiste na falta de apoio estrutural, tecnológico e financeiro aos pequenos produtores rurais, somada ao alto índice de desperdício de alimentos ao longo da cadeia de distribuição.")
    add_paragrafo(doc, "Atualmente, agricultores familiares enfrentam um conjunto de barreiras que se retroalimentam:")
    add_citacao(doc, "a) Exigências burocráticas e de garantias: Instituições financeiras tradicionais exigem garantias reais (terra, máquinas) que muitos pequenos produtores não possuem. A documentação exigida (histórico de crédito, projetos técnicos, registros de produção) constitui obstáculo adicional para produtores com baixo letramento burocrático.\n\nb) Análise de risco conservadora: Bancos priorizam produtores com maior potencial de escala, classificando o pequeno produtor como \"alto risco\" pela volatilidade de sua renda e dependência climática.\n\nc) Custos proibitivos e cortes de linhas subsidiadas: A elevação da taxa Selic e o custo do crédito — que em alguns casos supera 25% ao ano — tornam empréstimos proibitivos para margens de lucro estreitas. Linhas de crédito subsidiadas pelo governo foram suspensas recentemente.\n\nd) Bloqueios por monitoramento ambiental: O uso de imagens de satélite para monitoramento tem gerado bloqueios automáticos de crédito com base em alertas preliminares antes de análise humana detalhada.")
    add_paragrafo(doc, "As consequências diretas desse cenário incluem:")
    add_citacao(doc, "— Redução da produção e dos investimentos: sem financiamento para adquirir insumos, a produtividade cai.\n— Aumento no custo dos alimentos: a menor oferta no campo pressiona os preços para o consumidor final.\n— Crescimento da inadimplência e de recuperações judiciais no campo.\n— Riscos de abastecimento nacional.\n— Desperdício de alimentos nutritivos fora do padrão estético comercial.")

    # ==========================
    # 4 OBJETIVO
    # ==========================
    add_titulo(doc, "4 OBJETIVO")
    p = doc.add_paragraph(); r = p.add_run("4.1 Objetivo Geral"); r.bold = True
    add_paragrafo(doc, "Desenvolver o escopo e a primeira iteração conceitual de uma plataforma digital — denominada SeederLink — que conecte diretamente pequenos agricultores familiares a investidores de impacto por meio de microcrédito agrícola acessível, incorporando mecanismos contratuais que destinem alimentos excedentes a instituições assistenciais, contribuindo para as Metas 2.1 e 2.3 do ODS 2 da ONU.")
    
    p = doc.add_paragraph(); r = p.add_run("4.2 Objetivos Específicos"); r.bold = True
    add_citacao(doc, "a) Mapear e analisar os dados mais recentes sobre insegurança alimentar no Brasil (PNAD Contínua / EBIA 2024);\nb) Identificar e caracterizar o público-alvo por meio de personas representativas;\nc) Definir os requisitos funcionais e não funcionais da plataforma para a Sprint 1;\nd) Estruturar um modelo de negócio sustentável baseado em crowdfarming, empréstimo peer-to-peer (P2P lending) e economia circular;\ne) Elaborar o planejamento de evolução do projeto ao longo das Sprints subsequentes.")

    # ==========================
    # 5 REFERENCIAL TEÓRICO
    # ==========================
    add_titulo(doc, "5 REFERENCIAL TEÓRICO")
    p = doc.add_paragraph(); r = p.add_run("5.1 A Insegurança Alimentar no Brasil (2024–2025)"); r.bold = True
    add_paragrafo(doc, "Para fundamentar a viabilidade e a urgência do SeederLink, é imperativo analisar os dados mais recentes fornecidos pela Pesquisa Nacional por Amostra de Domicílios (PNAD) Contínua e pela Escala Brasileira de Insegurança Alimentar (EBIA). Segundo o IBGE, o Brasil registrou avanços notáveis entre 2023 e 2024, alcançando o menor patamar de fome da série histórica. O percentual de domicílios em situação de insegurança alimentar grave caiu de 4,1% para 3,2% em apenas um ano (IBGE, 2025).")
    
    tabela = doc.add_table(rows=4, cols=4)
    tabela.style = 'Table Grid'
    hdr_cells = tabela.rows[0].cells
    hdr_cells[0].text = 'Indicador'
    hdr_cells[1].text = '2023'
    hdr_cells[2].text = '2024'
    hdr_cells[3].text = 'Variação Absoluta'
    
    row = tabela.rows[1].cells
    row[0].text = 'Segurança Alimentar Plena'
    row[1].text = '72,4%'
    row[2].text = '75,8%'
    row[3].text = '+ 8,8 milhões'
    
    row = tabela.rows[2].cells
    row[0].text = 'Inseg. Alimentar Moderada'
    row[1].text = '—'
    row[2].text = '—'
    row[3].text = '– 1,86 milhão'
    
    row = tabela.rows[3].cells
    row[0].text = 'Inseg. Alimentar Grave (Fome)'
    row[1].text = '4,1%'
    row[2].text = '3,2%'
    row[3].text = '– 2 milhões'
    
    p = doc.add_paragraph("Tabela 1 — Indicadores de Segurança Alimentar (EBIA/IBGE), 2023–2024. Fonte: IBGE (2025).")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    add_paragrafo(doc, "Os dados revelam que a recuperação da segurança alimentar é um processo acelerado, mas que demanda consolidação de infraestruturas tecnológicas. A saída oficial do Mapa da Fome em 2024 é um marco, porém a permanência depende da eficiência logística na distribuição de excedentes (GOVERNO FEDERAL, 2025).")

    p = doc.add_paragraph(); r = p.add_run("5.2 A Agenda 2030 e o ODS 2"); r.bold = True
    add_paragrafo(doc, "O SeederLink está intrinsecamente vinculado ao ODS 2 (Fome Zero e Agricultura Sustentável). O foco reside na Meta 2.1 (garantir acesso a alimentos seguros e nutritivos) e na Meta 2.3 (dobrar produtividade e renda dos pequenos produtores). No Brasil, o direito à alimentação é garantido pela Emenda Constitucional nº 64/2010. O projeto busca operacionalizar tais metas através da redução de barreiras logísticas e acesso facilitado ao crédito.")

    p = doc.add_paragraph(); r = p.add_run("5.3 A Crise do Crédito Rural e Reflexos na Produção"); r.bold = True
    add_paragrafo(doc, "O Plano Safra 2025/2026 anunciou R$ 516,2 bilhões, no entanto, apenas 34% contam com juros equalizados; o restante segue livre mercado (próximo a 15% a.a.). Isso elevou o custo do dinheiro usado para custear produção de 12% para 14% ao ano. Ao remunerar alto títulos públicos, o Estado cria referência elevada e os créditos na ponta ficam inacessíveis para pequenos produtores rurais de margens baixas (BRAZIL ECONOMY, 2026).")

    p = doc.add_paragraph(); r = p.add_run("5.4 Barreiras Estruturais ao Pequeno Produtor"); r.bold = True
    add_paragrafo(doc, "Produtores rurais enfrentam barreiras que dificultam tomada de crédito formal: a falta de garantias exigidas pelos bancos, a análise de risco conservadora das instituições, além de suspensões repentinas sobre linhas de crédito. Também há bloqueios baseados em monitoramentos preliminares de satélite ambiental, inibindo acesso à liquidez inclusive a quem atua na conformidade (COMPRE RURAL, 2026; BRASIL AGRO, 2025).")

    # ==========================
    # 6 METODOLOGIA
    # ==========================
    add_titulo(doc, "6 METODOLOGIA")
    p = doc.add_paragraph(); r = p.add_run("6.1 O Ecossistema de Inovação e Modelo Pedagógico FIAP"); r.bold = True
    add_paragrafo(doc, "O desenvolvimento deste portfólio segue a filosofia de Experience Based Learning da FIAP (PBL). Projetos como o SeederLink utilizam metodologias ágeis (Sprints) e integram os pilares ESG para assegurar rigor técnico com impacto ético perante o ecossistema tecnológico, visando a demonstrações como a feira NEXT FIAP.")

    p = doc.add_paragraph(); r = p.add_run("6.2 Escopo do Produto: Sprint 1"); r.bold = True
    add_paragrafo(doc, "A primeira Sprint consolida a definição arquitetural da plataforma focada em conectar produtores necessitados com investidores interessados em gerar impacto e retorno em capital. Os requisitos funcionais primários são:")
    add_citacao(doc, "— Cadastro de necessidades de capital pelo agricultor (cultivo, localização, montante).\n— Simulador interno de rentabilidade (cenários de colheita/retorno em %).\n— Smart contracts de contrapartida social contra desperdício.\n— Geolocalização de proximidades e histórico gerencial.")
    
    p = doc.add_paragraph(); r = p.add_run("6.3 Análise de Stakeholders: Personas e Necessidades"); r.bold = True
    add_paragrafo(doc, "Persona 1 — João Batista (52 anos). Agricultor. Enfrenta dificuldade de captação formal, sofre ao ver 20% da safra sendo perdida pelos padrões de rede supermercadista e vivencia aumento constante de custo logístico. Necessita Microcrédito Justo e destino aos alimentos esteticamente defeituosos.")
    add_paragrafo(doc, "Persona 2 — Carlos Eduardo (34 anos). Investidor de Impacto. Conectado ao digital, ele tem aporte livre, foge da volatilidade comum e preza extrema transparência. Necessita de painel analítico que justifique seu capital nas bases da ODS.")
    
    p = doc.add_paragraph(); r = p.add_run("6.4 Arquitetura da Solução"); r.bold = True
    add_paragrafo(doc, "Para contemplar limitações como conectividade precária do campo, a adoção é da filosofia 'Offline-First' utilizando Progressive Web Apps (PWAs). A integração ao core se dá também por Gateways SMS permitindo transações via feature phones.")
    
    tabela2 = doc.add_table(rows=4, cols=2)
    tabela2.style = 'Table Grid'
    tabela2.rows[0].cells[0].text = 'Camada Tecnológica'
    tabela2.rows[0].cells[1].text = 'Componente e Função'
    tabela2.rows[1].cells[0].text = 'Interface e Offline'
    tabela2.rows[1].cells[1].text = 'PWAs (Web/Mobile) e Gateway SMS'
    tabela2.rows[2].cells[0].text = 'Dados e Notificação'
    tabela2.rows[2].cells[1].text = 'Cloud NoSQL e Push Services'
    tabela2.rows[3].cells[0].text = 'Geolocalização API'
    tabela2.rows[3].cells[1].text = 'Notificação por Proximidade e Rotas'
    p = doc.add_paragraph("Tabela 2 — Arquitetura Tecnológica. Fonte: Elaboração própria (2026).")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p = doc.add_paragraph(); r = p.add_run("6.5 Modelo de Negócio e Economia Circular"); r.bold = True
    add_paragrafo(doc, "Baseamento híbrido de crowdfarming e peer-to-peer lending, a ligação gera rentabilidade do usuário pelo retorno sobre a safra comercial ou em juros paralelos. Paralelamente o produtor repassa parte da colheita sob smart contracts, evitando polição por excedentes (Meta circular milha-zero).")

    p = doc.add_paragraph(); r = p.add_run("6.6 Planejamento da Equipe"); r.bold = True
    add_paragrafo(doc, "A Squad atua focada em funções gerenciais cruzadas: Davi e Murilo no pilar arquitetural e Core de software; Matheus e Isaac capitaneando experiência de perfil e captação; John Nicholas atuando na estrutura jurídica e alinhamento do mercado financeiro e adequações legais de landing P2P.")

    # ==========================
    # 7 RESULTADOS E DISCUSSÃO
    # ==========================
    add_titulo(doc, "7 RESULTADOS E DISCUSSÃO")
    p = doc.add_paragraph(); r = p.add_run("7.1 Gestão Logística e Economia Circular"); r.bold = True
    add_paragrafo(doc, "Ao internalizar o conceito milha-zero, prevemos minimizar custos e tempo, transformando a perda estrutural da safra em ativos socioambientais concretos. Isso fortalece o ESG perante o investidor garantindo auditorias locais precisas no suprimento de instituições carentes.")

    p = doc.add_paragraph(); r = p.add_run("7.2 Inclusão Digital no Campo"); r.bold = True
    add_paragrafo(doc, "O design via comando SMS abstrai a complexidade do Backend de forma que transações financeiras e logísticas fluem naturalizado independentemente do equipamento (device). Isso evita a restrição que plataformas altamente gráficas enfrentariam.")

    p = doc.add_paragraph(); r = p.add_run("7.3 Indicadores de Sustentabilidade"); r.bold = True
    add_paragrafo(doc, "Os KPIs consistem em análise tripla de resultados: Impacto em quilos doados contra escassez; Retorno Econômico aos atores e Preservação de Água/Solo frente aos resíduos sidos poupados de deposições.")

    # ==========================
    # 8 CONCLUSÃO E CRONOGRAMA DE EVOLUÇÃO
    # ==========================
    add_titulo(doc, "8 CONCLUSÃO E CRONOGRAMA DE EVOLUÇÃO")
    add_paragrafo(doc, "A elaboração da Sprint 1 confirmou alinhamento da plataforma SeederLink ao ODS 2 e as carências da EBIA 2024. O escopo demonstrou que as lacunas regulatórias bancárias podem ser contornadas por soluções horizontais e pulverizadas no capital.\nO roteiro de progresso consiste em Sprint 2: Desenvolvimento de Acessibilidade UI/UX e Gateway SMS para fase de testes Alfa com primeiros cooperados. As Sprints 3-7 abarcam finalização de simuladores de balanço e preparo de homologação para ambiente final.")

    # ==========================
    # REFERÊNCIAS BIBLIOGRÁFICAS
    # ==========================
    add_titulo(doc, "REFERÊNCIAS BIBLIOGRÁFICAS")
    refs = [
        "AGÊNCIA BRASIL. Número de lares com insegurança alimentar grave cai 19,9% no Brasil. Agência Brasil, 2025.",
        "BRASIL AGRO. Governo suspende linhas de crédito do Plano Safra por falta de recursos. Brasil Agro, 20 fev. 2025.",
        "BRAZIL ECONOMY. O agro não sofre por falta de crédito, mas pelo custo cada vez mais alto do dinheiro. BrazilEconomy, fev. 2026.",
        "COMPRE RURAL. Alerta de satélite passa a bloquear crédito rural e inverte ônus da prova no campo. Compre Rural, 21 fev. 2026.",
        "CONFEDERAÇÃO DA AGRICULTURA E PECUÁRIA DO BRASIL (CNA). Suspensão de contratações do Crédito Rural Subvencionado no PAP 2024–2025. CNA Brasil, 12 fev. 2026.",
        "FIAP. Manual de Atividade do Trabalho de Conclusão de Curso (TCC). FIAP, [s.d.].",
        "GOVERNO FEDERAL. Brasil volta ao menor patamar de fome da história. Governo Federal / SECOM, 2025.",
        "GOVERNO FEDERAL. Brasil atinge menor patamar de pessoas em situação de fome da história. MDS, 2025.",
        "IBGE. Fome atinge 6,48 milhões de pessoas no Brasil, menor nível em 20 anos. G1, 2025.",
        "IPEA. ODS 2 — Fome Zero e Agricultura Sustentável. IPEA, [s.d.].",
        "NAÇÕES UNIDAS NO BRASIL. Sustainable Development Goal 2: Fome Zero e Agricultura Sustentável. ONU Brasil, [s.d.]."
    ]
    for r in refs:
        p = doc.add_paragraph(r)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(12)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Salva
    file_path = os.path.join(os.getcwd(), 'DaviSilva_RM571722_fase1_PBL.docx')
    doc.save(file_path)
    print(f"Documento DOCX salvo com sucesso em: {file_path}")

if __name__ == '__main__':
    main()
