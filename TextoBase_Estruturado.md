
================================================================================
                                     CAPA
================================================================================

                                     FIAP
                   FACULDADE DE INFORMÁTICA E ADMINISTRAÇÃO PAULISTA

                        Engenharia de Software — 1º Ano


                                  SEEDERLINK
        Plataforma Digital de Microcrédito Agrícola e Combate ao Desperdício
              de Alimentos à Luz do ODS 2 da Agenda 2030 da ONU


                         Escopo do Produto — Sprint 1

Equipe:
    Davi Antonino Nunes da Silva          RM 571722
    Murilo Santini Chequer                RM 550198
    John Nicholas Fialho Silva            RM 572119
    Matheus Rissato Crispim               RM 571038
    Isaac Nilton Alvarenga da Silva       RM 573766

Turma: [Turma]

Empresa simulada: The Future is Now

                              São Paulo — 2026

================================================================================
                                   RESUMO
================================================================================

O presente documento constitui o portfólio oficial da Sprint 1 do projeto
SeederLink, desenvolvido no âmbito da disciplina de Engenharia de Software do
Centro Universitário FIAP, sob a metodologia pedagógica de Problem-Based
Learning (PBL). O projeto insere-se no desafio "Contra a Fome", proposto pela
empresa simulada The Future is Now em articulação com o Objetivo de
Desenvolvimento Sustentável 2 (ODS 2) da Organização das Nações Unidas — Fome
Zero e Agricultura Sustentável.

A solução proposta consiste em uma plataforma digital inovadora que opera como
ponte direta entre pequenos agricultores familiares e investidores de impacto,
viabilizando o acesso a microcrédito com juros justos e, simultaneamente,
combatendo o desperdício de alimentos por meio de cláusulas contratuais
inteligentes que destinam insumos excedentes a instituições assistenciais,
creches e bancos de alimentos. O escopo abrange a análise do problema da
insegurança alimentar no Brasil com base em dados do IBGE (PNAD Contínua /
EBIA 2024), a identificação de personas representativas do público-alvo, a
definição arquitetural do Produto Mínimo Viável (MVP) e o alinhamento
estratégico com as Metas 2.1 e 2.3 da ODS 2.

Palavras-chave: Insegurança Alimentar; ODS 2; Microcrédito Agrícola;
Agricultura Familiar; Plataforma Digital; Combate ao Desperdício.

================================================================================
                                   SUMÁRIO
================================================================================

1    INTRODUÇÃO ............................................................... XX
2    JUSTIFICATIVA ............................................................ XX
3    DELIMITAÇÃO DO PROBLEMA ................................................. XX
4    OBJETIVO ................................................................ XX
  4.1  Objetivo Geral ....................................................... XX
  4.2  Objetivos Específicos ................................................ XX
5    REFERENCIAL TEÓRICO ..................................................... XX
  5.1  A Insegurança Alimentar no Brasil (2024–2025) ........................ XX
  5.2  A Agenda 2030 e o ODS 2 .............................................. XX
  5.3  A Crise do Crédito Rural e seus Reflexos na Produção Familiar ....... XX
  5.4  Barreiras Estruturais ao Pequeno Produtor ............................ XX
6    METODOLOGIA ............................................................. XX
  6.1  O Ecossistema de Inovação e o Modelo Pedagógico FIAP ................ XX
  6.2  Escopo do Produto: Sprint 1 .......................................... XX
  6.3  Análise de Stakeholders: Personas e Necessidades ..................... XX
  6.4  Arquitetura da Solução ............................................... XX
  6.5  Modelo de Negócio e Economia Circular ................................ XX
  6.6  Planejamento da Equipe ............................................... XX
7    RESULTADOS E DISCUSSÃO .................................................. XX
  7.1  Gestão Logística e Economia Circular na Agricultura Familiar ........ XX
  7.2  Inclusão Digital no Campo ............................................ XX
  7.3  Indicadores de Sustentabilidade e Impacto ............................ XX
8    CONCLUSÃO E CRONOGRAMA DE EVOLUÇÃO ...................................... XX
     REFERÊNCIAS BIBLIOGRÁFICAS .............................................. XX

================================================================================
                              LISTA DE TABELAS
================================================================================

Tabela 1 — Indicadores de Segurança Alimentar (EBIA/IBGE), 2023–2024 ....... XX
Tabela 2 — Arquitetura Tecnológica do SeederLink ............................ XX

================================================================================
1    INTRODUÇÃO
================================================================================

    A problemática da fome e da má-nutrição permanece como um dos desafios mais
persistentes da civilização contemporânea, exigindo abordagens que transcendam
a assistência social básica e integrem soluções tecnológicas de alta
eficiência. No Brasil, o cenário da insegurança alimentar apresenta flutuações
significativas na última década, influenciadas por variáveis macroeconômicas,
políticas públicas e desastres climáticos. O Objetivo de Desenvolvimento
Sustentável 2 (ODS 2) da Organização das Nações Unidas estabelece, entre suas
metas prioritárias, a erradicação da fome, a garantia da segurança alimentar,
a melhoria da nutrição e a promoção da agricultura sustentável até 2030
(NAÇÕES UNIDAS, 2015).

    No contexto do desafio pedagógico "Contra a Fome", proposto na disciplina
de Engenharia de Software da FIAP sob a coordenação da empresa simulada The
Future is Now, este documento apresenta o escopo do produto SeederLink —
plataforma digital projetada para atuar na interseção entre a abundância de
produção agrícola e a precariedade do acesso nutricional em bolsões de
vulnerabilidade social. O projeto é desenvolvido sob a liderança dos
profissionais da The Future is Now: Thiago (líder, Engenharia de Software),
Martins (Gestão de Projetos e BI/BA), Rodrigo (Security e ERPs), Paula
(doutora em Engenharia de TI, especialista em Indústria 4.0 e Sociedade 5.0)
e Camila (Gestão e Administração de Pessoas).

    A análise inicial conduzida nesta Sprint 1 revela que o desperdício de
alimentos perecíveis em pequenas e médias propriedades rurais não decorre da
falta de demanda, mas sim de uma falha crítica na infraestrutura de
comunicação, logística de última milha e, sobretudo, no acesso ao crédito
rural. Enquanto toneladas de hortaliças são descartadas por falta de
escoamento imediato, instituições assistenciais e redes de ensino municipal
enfrentam dificuldades orçamentárias para garantir dietas ricas em alimentos
frescos e nutritivos. Paralelamente, o custo elevado do crédito rural — com
juros livres próximos de 15% ao ano — inviabiliza investimentos produtivos por
parte dos agricultores familiares, criando um ciclo de prejuízo financeiro e
desperdício ambiental.

    A proposta do SeederLink é, portanto, atuar como um orquestrador digital
que conecta diretamente investidores de impacto a pequenos produtores rurais,
viabilizando microcrédito acessível e, como contrapartida contratual,
destinando alimentos excedentes a instituições sociais — combatendo
simultaneamente a fome e o desperdício.

================================================================================
2    JUSTIFICATIVA
================================================================================

    A construção do projeto SeederLink justifica-se pela convergência de três
fatores críticos que, isoladamente, já representariam desafios significativos,
mas cuja combinação gera um cenário de urgência social e oportunidade
tecnológica.

    Em primeiro lugar, a persistência da insegurança alimentar. Embora o
Brasil tenha alcançado em 2024 o menor patamar de fome de sua série histórica
— com a insegurança alimentar grave caindo de 4,1% para 3,2% dos domicílios
—, ainda existem aproximadamente 18,9 milhões de famílias enfrentando algum
grau de insegurança alimentar, o que corresponde a quase um quarto dos lares
brasileiros (IBGE, 2025). A saída oficial do Mapa da Fome da FAO/ONU em 2024
é um marco, porém a fragilidade dessas conquistas foi demonstrada pelo
ressurgimento de indicadores negativos entre 2018 e 2022, evidenciando que a
segurança alimentar demanda não apenas políticas públicas, mas infraestruturas
tecnológicas resilientes que impeçam retrocessos.

    Em segundo lugar, a crise do crédito rural. O Plano Safra 2025/2026
anunciou volume recorde de R$ 516,2 bilhões para o setor agropecuário. No
entanto, apenas 34% desse montante (R$ 174,6 bilhões) conta com juros
equalizados pelo governo; os demais 66% provêm de recursos livres com taxas
próximas de 15% ao ano (BRAZIL ECONOMY, 2026). Na prática, o custo do
dinheiro para o custeio da produção saltou de aproximadamente 12% para 14% ao
ano em apenas uma safra. Para o pequeno agricultor familiar, cujas margens de
lucro são estreitas, esse cenário torna o financiamento proibitivo. Somente no
último mês, 41 mil fazendas de grande porte ficaram sem crédito por atrasos
burocráticos de bancos, demonstrando que o problema é sistêmico e afeta toda a
cadeia produtiva.

    Em terceiro lugar, o desperdício estrutural. Estima-se que parcela
considerável da produção de pequenos agricultores familiares não alcance o
mercado consumidor devido a barreiras de informação, transporte e, sobretudo,
ao padrão estético exigido pelos grandes supermercados — alimentos
perfeitamente nutritivos, porém com imperfeições visuais mínimas, são
descartados sem destinação alternativa. Esse desperdício gera prejuízo ao
produtor, emissões de metano pela decomposição orgânica e privação nutricional
às populações vulneráveis.

    O projeto SeederLink foca primariamente nas Metas 2.1 e 2.3 da ODS 2 da
ONU. A Meta 2.1 estipula o acesso universal a alimentos seguros e nutritivos
até 2030. A Meta 2.3 visa dobrar a produtividade agrícola e a renda dos
pequenos produtores. A falta de logística inteligente e de conexão direta
entre financiadores, produtores e consumidores finais é a raiz dessa dor. A
plataforma proposta busca operacionalizar essas metas por meio da otimização
de recursos já existentes na cadeia produtiva, inserindo tecnologia como
catalisador para a eficiência que as políticas públicas, isoladamente, nem
sempre conseguem atingir no nível micro-logístico.

================================================================================
3    DELIMITAÇÃO DO PROBLEMA
================================================================================

    O problema central que o SeederLink se propõe a resolver consiste na falta
de apoio estrutural, tecnológico e financeiro aos pequenos produtores rurais,
somada ao alto índice de desperdício de alimentos ao longo da cadeia de
distribuição.

    Atualmente, agricultores familiares enfrentam um conjunto de barreiras que
se retroalimentam:

    a) Exigências burocráticas e de garantias: Instituições financeiras
    tradicionais exigem garantias reais (terra, máquinas) que muitos pequenos
    produtores não possuem. A documentação exigida — histórico de crédito,
    projetos técnicos, registros de produção — constitui obstáculo adicional
    para produtores com baixo letramento burocrático.

    b) Análise de risco conservadora: Bancos priorizam produtores com maior
    potencial de escala, classificando o pequeno produtor como "alto risco"
    pela volatilidade de sua renda e dependência climática. A ausência de
    assistência técnica e extensão rural dificulta a elaboração de projetos
    de investimento viáveis para aprovação bancária.

    c) Custos proibitivos e cortes de linhas subsidiadas: A elevação da taxa
    Selic e o custo do crédito — que em alguns casos supera 25% ao ano —
    tornam empréstimos proibitivos para margens de lucro estreitas. Linhas de
    crédito subsidiadas pelo governo foram suspensas, interrompendo o fluxo
    de novos investimentos para milhares de produtores.

    d) Bloqueios por monitoramento ambiental: O uso de imagens de satélite
    para monitoramento ambiental tem gerado bloqueios automáticos de crédito.
    Frequentemente, esses bloqueios ocorrem por alertas preliminares antes de
    análise humana detalhada, prejudicando produtores que cumprem a
    legislação ambiental.

    As consequências diretas desse cenário incluem:

    — Redução da produção e dos investimentos: sem financiamento para adquirir
      insumos (fertilizantes, sementes), a produtividade cai, gerando
      incertezas sobre safras subsequentes.
    — Aumento no custo dos alimentos: a menor oferta no campo, combinada com
      o alto custo dos insumos, pressiona os preços para o consumidor final e
      alimenta a inflação.
    — Crescimento da inadimplência e de recuperações judiciais: produtores
      com dívidas acumuladas e perdas climáticas enfrentam dificuldades
      financeiras severas, elevando o número de recuperações judiciais
      no campo.
    — Riscos de abastecimento: com 194 mil produtores com dificuldades de
      acesso ao crédito, a capacidade produtiva nacional fica comprometida.
    — Desperdício de alimentos nutritivos: produtos fora do padrão estético
      comercial são descartados, enquanto populações vulneráveis carecem de
      acesso a alimentos frescos.

================================================================================
4    OBJETIVO
================================================================================

4.1  Objetivo Geral

    Desenvolver o escopo e a primeira iteração conceitual de uma plataforma
digital — denominada SeederLink — que conecte diretamente pequenos
agricultores familiares a investidores de impacto por meio de microcrédito
agrícola acessível, incorporando mecanismos contratuais que destinem alimentos
excedentes a instituições assistenciais, contribuindo para as Metas 2.1 e 2.3
do ODS 2 da ONU.

4.2  Objetivos Específicos

    a) Mapear e analisar os dados mais recentes sobre insegurança alimentar no
    Brasil (PNAD Contínua / EBIA 2024) para fundamentar quantitativamente a
    relevância do problema;

    b) Identificar e caracterizar o público-alvo por meio de personas
    representativas, compreendendo suas dores, necessidades e restrições
    tecnológicas;

    c) Definir os requisitos funcionais e não funcionais da plataforma para a
    Sprint 1, incluindo a arquitetura técnica multiplataforma e os canais de
    comunicação acessíveis (PWA, SMS);

    d) Estruturar um modelo de negócio sustentável baseado em crowdfarming,
    empréstimo peer-to-peer (P2P lending) e economia circular, com
    contrapartida social obrigatória;

    e) Elaborar o planejamento de evolução do projeto ao longo das Sprints
    subsequentes, alinhando-o ao cronograma pedagógico da FIAP.

================================================================================
5    REFERENCIAL TEÓRICO
================================================================================

5.1  A Insegurança Alimentar no Brasil (2024–2025)

    Para fundamentar a viabilidade e a urgência do SeederLink, é imperativo
analisar os dados mais recentes fornecidos pela Pesquisa Nacional por Amostra
de Domicílios (PNAD) Contínua e pela Escala Brasileira de Insegurança
Alimentar (EBIA). Segundo o IBGE, o Brasil registrou avanços notáveis entre
2023 e 2024, alcançando o menor patamar de fome da série histórica. O
percentual de domicílios em situação de insegurança alimentar grave —
caracterizada pela privação severa de alimentos que atinge inclusive crianças
— caiu de 4,1% para 3,2% em apenas um ano (IBGE, 2025).

    Essa redução absoluta representa a saída de aproximadamente dois milhões
de pessoas da condição de subalimentação extrema. Entretanto, a análise
qualitativa indica que 18,9 milhões de famílias ainda enfrentam algum grau de
insegurança alimentar — leve, moderada ou grave —, correspondendo a quase um
quarto dos lares brasileiros (AGÊNCIA BRASIL, 2025).

    Tabela 1 — Indicadores de Segurança Alimentar (EBIA/IBGE), 2023–2024.

    +--------------------------------------+--------+--------+-----------------+
    | Indicador                            | 2023   | 2024   | Variação (pess.)|
    +--------------------------------------+--------+--------+-----------------+
    | Segurança Alimentar Plena            | 72,4%  | 75,8%  | + 8,8 milhões   |
    | Inseg. Alimentar Moderada            | —      | —      | – 1,86 milhão   |
    | Inseg. Alimentar Grave (Fome)        | 4,1%   | 3,2%   | – 2 milhões     |
    +--------------------------------------+--------+--------+-----------------+
    Fonte: IBGE — PNAD Contínua / EBIA (2025).


    Os dados revelam que a recuperação da segurança alimentar é um processo
acelerado, mas que demanda a consolidação de infraestruturas tecnológicas que
impeçam novos retrocessos. A saída oficial do Brasil do Mapa da Fome da
FAO/ONU em 2024 é um marco histórico, porém a permanência desse status
depende da eficiência na distribuição de excedentes agrícolas (GOVERNO
FEDERAL, 2025).

5.2  A Agenda 2030 e o ODS 2

    O SeederLink está intrinsecamente vinculado ao ODS 2, que visa erradicar a
fome, alcançar a segurança alimentar, melhorar a nutrição e promover a
agricultura sustentável (NAÇÕES UNIDAS, 2015). O foco do projeto reside nas
seguintes metas:

    Meta 2.1 — Nações Unidas: "Até 2030, acabar com a fome e garantir o
    acesso de todas as pessoas, em particular os pobres e pessoas em situações
    vulneráveis, incluindo crianças, a alimentos seguros, nutritivos e
    suficientes durante todo o ano."

    Meta 2.1 — Brasil: "Até 2030, erradicar a fome e garantir o acesso de
    todas as pessoas, em particular os pobres e pessoas em situações
    vulneráveis, incluindo crianças e idosos, a alimentos seguros,
    culturalmente adequados, saudáveis e suficientes durante todo o ano."

    Meta 2.3 — Nações Unidas: "Até 2030, dobrar a produtividade agrícola e a
    renda dos pequenos produtores de alimentos, particularmente das mulheres,
    povos indígenas, agricultores familiares, pastores e pescadores, inclusive
    por meio de acesso seguro e igual à terra, outros recursos produtivos e
    insumos, conhecimento, serviços financeiros, mercados e oportunidades de
    agregação de valor e de emprego não agrícola."

    Meta 2.4 — Nações Unidas: "Até 2030, garantir sistemas sustentáveis de
    produção de alimentos e implementar práticas agrícolas resilientes, que
    aumentem a produtividade e a produção, que ajudem a manter os
    ecossistemas, que fortaleçam a capacidade de adaptação às mudanças
    climáticas, às condições meteorológicas extremas, secas, inundações e
    outros desastres, e que melhorem progressivamente a qualidade da terra e
    do solo."

    No ordenamento jurídico brasileiro, o direito à alimentação é garantido
pela Constituição Federal desde a Emenda Constitucional nº 64/2010. A
estratégia do SeederLink busca operacionalizar esse direito por meio da
otimização de recursos já existentes na cadeia produtiva, com foco na
eliminação de barreiras de informação, crédito e logística.

5.3  A Crise do Crédito Rural e seus Reflexos na Produção Familiar

    A compreensão do cenário que o SeederLink pretende transformar exige uma
análise do custo do crédito rural no Brasil contemporâneo. O Plano Safra
2025/2026 anunciou volume recorde de R$ 516,2 bilhões. Em termos de oferta, o
capital está disponível. O ponto central, frequentemente relegado no debate, é
que esse crédito nunca foi tão caro. Apenas 34% do total (R$ 174,6 bilhões)
conta com juros reduzidos por meio de equalização governamental; os 66%
restantes operam com taxas que acompanham a economia, hoje próximas de 15% ao
ano. Esse movimento elevou o custo do dinheiro para custeio da produção de
cerca de 12% para 14% ao ano em apenas uma safra (BRAZIL ECONOMY, 2026).

    Para entender por que o crédito doméstico se tornou tão pesado, é preciso
observar o próprio custo do dinheiro no país. Títulos da dívida brasileira em
dólar, com vencimento de longo prazo, remuneram mais de 7% ao ano. Quando o
Estado paga esse prêmio, cria uma referência elevada para todo o sistema
financeiro: bancos e investidores dificilmente emprestam ao produtor rural por
custo menor do que ganhariam financiando o governo. Esse efeito se propaga
pela economia, amplia os spreads bancários e encarece o crédito na ponta.

    O resultado prático é uma situação análoga a ter acesso a financiamento
elevado, porém com parcelas que crescem velozmente — cenário incompatível com
as margens estreitas da agricultura familiar. Para o governo, alternativas ao
sistema bancário tradicional — como recursos próprios ou financiamento direto
com fornecedores de insumos — têm ganhado força, mas ainda são insuficientes
para suprir a demanda (CNA BRASIL, 2026).

5.4  Barreiras Estruturais ao Pequeno Produtor

    O diagnóstico das barreiras enfrentadas pelos agricultores de pequeno
porte para acessar investimentos e crédito rural revela obstáculos múltiplos,
mesmo com a existência de programas como o Pronaf (Programa Nacional de
Fortalecimento da Agricultura Familiar):

    Exigências burocráticas e de garantias — Instituições financeiras
    tradicionais exigem garantias reais (terra, máquinas), que muitos
    pequenos produtores não possuem ou não podem alienar. O processo de
    solicitação requer histórico de crédito, projetos técnicos e registros
    de produção que produtores familiares têm dificuldade em organizar.

    Barreiras operacionais e de risco — Bancos tendem a focar em produtores
    com maior potencial de escala, classificando o pequeno produtor como de
    "alto risco" pela volatilidade da renda e dependência climática. A
    ausência de assistência técnica impede a elaboração de projetos de
    investimento viáveis.

    Fatores econômicos recentes (2025/2026) — A elevação da taxa Selic e o
    custo do crédito (em alguns casos superior a 25% ao ano) tornam
    empréstimos proibitivos. Registraram-se suspensões de linhas de crédito
    subsidiadas pelo governo, interrompendo o fluxo de investimentos para
    milhares de produtores (BRASIL AGRO, 2025).

    Monitoramento ambiental — O uso de imagens de satélite para
    monitoramento tem gerado bloqueios automáticos de crédito com base em
    alertas preliminares, antes de análise humana detalhada, prejudicando
    produtores que cumprem a legislação (COMPRE RURAL, 2026).

================================================================================
6    METODOLOGIA
================================================================================

6.1  O Ecossistema de Inovação e o Modelo Pedagógico FIAP

    O desenvolvimento deste portfólio segue a filosofia de Experience Based
Learning adotada pela FIAP, na qual o conhecimento é consolidado por meio do
enfrentamento de desafios reais propostos por parceiros empresariais e órgãos
governamentais. O modelo incentiva concisão, consistência e aplicabilidade das
soluções, preparando o discente para o mercado de tecnologia com visão crítica
sobre o impacto social da engenharia de software.

    O projeto SeederLink é conduzido sob a égide de metodologias ágeis e
Design Sprints, organizadas ao longo das Fases 1 a 7 do projeto pedagógico.
A integração de conceitos de ESG (Governança Ambiental, Social e Corporativa)
no currículo assegura que o desenvolvimento do sistema represente não apenas
um exercício técnico, mas um compromisso ético com a sustentabilidade global.
O evento NEXT FIAP Festival constitui a culminação do processo, onde os
melhores projetos são apresentados a bancas examinadoras e potenciais
investidores.

6.2  Escopo do Produto: Sprint 1

    A primeira fase do desenvolvimento concentrou-se na definição clara do
problema e no mapeamento das necessidades dos usuários. O escopo foi
delimitado para atender prioritariamente duas frentes complementares:

    a) Pequenos e médios produtores rurais que necessitam de capital acessível
    para custeio e investimento produtivo, e que possuem excedentes de
    alimentos perecíveis sem destinação comercial;

    b) Investidores de impacto que desejam aplicar capital na economia real
    com transparência, retorno financeiro e geração de impacto
    socioambiental mensurável.

    A Sprint 1 resultou na elaboração de um protótipo conceitual que prioriza
a agilidade na conexão entre oferta de capital e demanda produtiva, utilizando
uma arquitetura digital acessível.

    Os requisitos funcionais identificados incluem:
    — Cadastro de necessidades de capital pelo agricultor (tipo de cultivo,
      montante necessário, prazo, localização);
    — Simulador interno de rentabilidade para o investidor (cenários de
      colheita, porcentagem de retorno, juros);
    — Contratos inteligentes com cláusula de contrapartida social: destinação
      obrigatória de alimentos imperfeitos a instituições assistenciais;
    — Cruzamento geográfico inteligente entre ofertas de investimento e
      demandas produtivas;
    — Histórico de transações rastreável para geração de relatórios de
      impacto social.

6.3  Análise de Stakeholders: Personas e Necessidades

    A eficácia da plataforma depende da correta interpretação das dores de
seus usuários. Foram desenvolvidas duas personas principais:

    PERSONA 1 — O Pequeno Agricultor (quem precisa de capital)

    Nome: João Batista, 52 anos, agricultor familiar.
    Perfil: Trabalha na terra desde jovem, produzindo hortaliças. Possui
    amplo conhecimento de cultivo, porém acesso limitado a tecnologias
    financeiras e crédito formal.
    Dores: (i) Não consegue crédito nos bancos tradicionais por falta de
    garantias formais; (ii) Sofre ao ver cerca de 20% de sua colheita ser
    descartada por não atingir o padrão estético dos supermercados —
    alimentos perfeitamente nutritivos, mas com imperfeições visuais
    mínimas; (iii) O custo dos insumos cresce, enquanto os juros do crédito
    disponível inviabilizam o plantio de safras subsequentes.
    Necessidade: Acesso a microcrédito com juros justos, conexão com
    investidores de impacto e um destino digno para os alimentos não
    comercializados convencionalmente.


    PERSONA 2 — O Investidor de Impacto (quem financia)

    Nome: Carlos Eduardo, 34 anos, analista de sistemas e investidor.
    Perfil: Conectado e com capital disponível. Busca diversificar
    investimentos fugindo da volatilidade dos mercados tradicionais.
    Dores: (i) Deseja investir na economia real, mas exige transparência
    total sobre a destinação do capital; (ii) Necessita de plataforma
    digital confiável onde possa investir diretamente em um produtor,
    calcular e acompanhar retornos potenciais com base no montante inicial;
    (iii) Quer a certeza de que está gerando impacto socioambiental
    mensurável.
    Necessidade: Uma plataforma que ofereça simulação de rentabilidade,
    rastreabilidade do investimento e certificação de impacto social.


    A análise dessas personas revelou que a barreira tecnológica é uma
restrição real: a falta de internet estável em áreas rurais e o baixo
letramento digital em determinadas faixas etárias exigem que o SeederLink
ofereça experiência de uso extremamente simplificada e robusta.

6.4  Arquitetura da Solução

    Para garantir acessibilidade universal, a arquitetura do SeederLink
baseia-se em modelo multiplataforma. O núcleo da aplicação consiste em um
Progressive Web App (PWA), que combina a leveza de um site com a
funcionalidade de um aplicativo nativo, podendo ser "instalado" em
smartphones sem ocupar grande espaço de armazenamento. A integração com
gateways de SMS permite que produtores sem planos de dados ativos interajam
com o sistema, enviando comandos simples para registrar ofertas ou confirmar
recebimentos.

    O paradigma adotado é o "Offline-First": funcionalidades críticas
permanecem operantes mesmo sem sinal de internet, com sincronização
automática dos dados ao servidor central quando a conexão é restabelecida. A
tecnologia de Service Workers gerencia cache e requisições de rede de forma
inteligente. A integração via SMS opera como tradutor de protocolos: uma
mensagem de texto enviada pelo agricultor é recebida pelo gateway, convertida
em requisição API e processada pelo backend. Esse nível de abstração técnica
é invisível para o usuário final.

    A infraestrutura de backend utiliza serviços em nuvem para garantir
escalabilidade, alta disponibilidade e operação ininterrupta (24/7). A
segurança dos dados é assegurada por protocolos de criptografia e
autenticação robustos.

    Tabela 2 — Arquitetura Tecnológica do SeederLink.

    +--------------------+-------------------+--------------------------------+
    | Camada Tecnológica | Componente        | Finalidade                     |
    +--------------------+-------------------+--------------------------------+
    | Interface Usuário  | PWA (Mobile/Web)  | Acesso leve e multiplataforma  |
    | Canal Emergência   | Gateway de SMS    | Inclusão de usuários offline   |
    | Localização        | Geofencing API    | Notificação por proximidade    |
    | Banco de Dados     | Cloud NoSQL       | Escalabilidade de registros    |
    | Notificações       | Push & SMS        | Alertas de disponibilidade     |
    | Processamento      | Cloud Computing   | Backend 24/7 e cruzamento      |
    +--------------------+-------------------+--------------------------------+
    Fonte: Elaboração própria (2026).

6.5  Modelo de Negócio e Economia Circular

    O software funcionará como ponte direta B2B (business-to-business),
conectando o pequeno agricultor familiar ao investidor. O modelo opera em
três pilares:

    a) Captação: O agricultor cadastra sua necessidade de capital para fazer
    a safra girar — tipo de cultivo, montante requerido, localização e
    prazo.

    b) Rentabilidade: O investidor aporta o valor e, por meio de simulador
    interno, calcula retornos baseados em diferentes cenários de colheita.
    O retorno ocorre por porcentagem da safra comercializada como lucro,
    além do pagamento de juros competitivos atrelados ao CDI.

    c) Combate ao desperdício (contrapartida obrigatória): No contrato
    inteligente da plataforma, o agricultor se compromete a destinar os
    alimentos imperfeitos — aqueles que seriam desperdiçados por não
    atingirem o padrão estético comercial — a instituições de doação,
    creches e bancos de alimentos parceiros.

    Esse modelo configura um investimento inteligente: o investidor obtém
retorno financeiro e, simultaneamente, seu capital financia diretamente
pessoas que, no dia a dia, transformam o cenário da alimentação de populações
vulneráveis. São produtos essenciais — que não podem faltar à mesa de
crianças, trabalhadores e adolescentes — cuja produção é financiada de forma
sustentável.

    A plataforma também atrairá mercados de pequeno, médio e grande porte
como consumidores dos produtos, e utilizará os dados agregados de oferta e
demanda para orientar investidores sobre quais setores de produção e culturas
orgânicas apresentam maior potencial de retorno. Reservas financeiras geradas
por usuários premium assegurarão garantias aos investidores.

6.6  Planejamento da Equipe

    O projeto é desenvolvido pela equipe de estudantes da FIAP, atuando como
squad de Engenharia de Software sob as diretrizes dos líderes da empresa
simulada The Future is Now.

    — Desenvolvimento da plataforma e arquitetura: Davi e Murilo
    — Desenvolvimento e captação de perfis de usuários: Isaac e Matheus
    — Desenvolvimento ligado a questões jurídicas e mercado financeiro: Nicolas

    O desenvolvimento ocorrerá em ambientes virtuais com computação em nuvem,
garantindo acesso colaborativo e operação contínua da solução.

================================================================================
7    RESULTADOS E DISCUSSÃO
================================================================================

7.1  Gestão Logística e Economia Circular na Agricultura Familiar

    O diferencial estratégico do SeederLink reside em sua capacidade de
transformar uma falha de mercado em modelo de economia circular. Ao evitar o
descarte de alimentos, o projeto reduz emissões de metano decorrentes da
decomposição de matéria orgânica e preserva recursos hídricos e energéticos
investidos na produção. A plataforma incentiva o manejo sustentável da terra
ao valorizar a produção local e reduzir a necessidade de transporte de longa
distância, de alta pegada de carbono.

    A logística proposta foca no conceito de "milha zero", onde a proximidade
geográfica entre produtor e instituição receptora minimiza custos e tempo de
trânsito — fator crucial para alimentos altamente perecíveis como folhosas e
frutas maduras. A Sprint 1 vislumbrou possibilidade de parcerias futuras com
órgãos de defesa civil e departamentos de logística municipal para atuação em
situações de crise ou em rotas programadas de coleta.

7.2  Inclusão Digital no Campo

    A implementação de soluções digitais para o setor agrário brasileiro
demanda compreensão profunda das limitações de hardware e conectividade. Ao
contrário do ambiente urbano, as áreas rurais frequentemente dependem de
conexões instáveis ou inexistentes. A abordagem Offline-First garante
funcionalidades críticas mesmo sem sinal de internet, sincronizando dados com
o servidor assim que a conexão é restabelecida.

    No caso específico da integração SMS, o SeederLink atua como tradutor de
protocolos: uma mensagem de texto simples enviada pelo agricultor é recebida
por gateway, convertida em requisição API JSON e processada pelo backend como
entrada via interface gráfica. Esse nível de abstração garante que João Batista,
com seu telefone básico de teclas (feature phone), interaja com o mesmo
sistema que Carlos Eduardo visualiza em um painel de investimento moderno e
intuitivo.

7.3  Indicadores de Sustentabilidade e Impacto

    A sustentabilidade do SeederLink é avaliada por indicadores triplos:

    — Impacto social: redução da insegurança alimentar via destinação de
      excedentes a instituições assistenciais;
    — Viabilidade econômica: redução de perdas financeiras para o produtor
      e retorno para o investidor;
    — Preservação ambiental: redução de desperdício orgânico e emissões de
      gases de efeito estufa.

    Ao contrário de modelos assistencialistas puros, o SeederLink promove a
autonomia dos atores locais. O produtor não é apenas um beneficiário passivo,
mas um parceiro estratégico que recebe visibilidade social e, potencialmente,
incentivos fiscais ou selos de sustentabilidade por sua atuação. O investidor,
por sua vez, obtém retorno financeiro e impacto social mensurável — um
"investimento inteligente" que leva capital para o setor que mais precisa dele.

    No contexto global, o projeto ressoa com a Meta 2.4 da ONU, que foca na
resiliência dos sistemas de produção de alimentos frente a desastres e
mudanças climáticas. A agilidade na distribuição local constitui a melhor
defesa contra interrupções em cadeias de suprimento globais.

    A evolução do projeto nas próximas Sprints contemplará a integração de
módulos de educação nutricional, permitindo que instituições recebam não
apenas o alimento, mas orientações sobre aproveitamento integral dos
ingredientes e técnicas de conservação, fechando o ciclo de conhecimento e
nutrição proposto pelo ODS 2.

================================================================================
8    CONCLUSÃO E CRONOGRAMA DE EVOLUÇÃO
================================================================================

    A conclusão desta Sprint 1 reafirma a viabilidade técnica e a relevância
social do projeto SeederLink. A estruturação do escopo, o alinhamento com as
Metas 2.1 e 2.3 da ODS 2 e a identificação precisa das personas fornecem a
fundação necessária para o desenvolvimento do protótipo funcional na Sprint 2.

    Os dados do IBGE de 2024 demonstram que o Brasil avança na erradicação da
fome, porém a fragilidade dessas conquistas — evidenciada pelo retrocesso de
2018–2022 — exige que soluções tecnológicas ágeis e resilientes sustentem esse
progresso. O SeederLink propõe uma abordagem inovadora ao combinar
microcrédito acessível, investimento de impacto e economia circular em uma
única plataforma digital, democratizando tanto o acesso ao capital produtivo
quanto a destinação de alimentos excedentes.

    Os próximos passos incluem:

    Sprint 2 — Desenvolvimento da interface de usuário (UI) focada em
    acessibilidade, implementação da camada de integração SMS e início dos
    testes alfa com grupos selecionados de produtores rurais.

    Sprints 3–7 — Implementação do simulador de rentabilidade para
    investidores, integração de contratos inteligentes, módulo de educação
    nutricional e preparação para apresentação no NEXT FIAP Festival.

    O compromisso da equipe, pautado pela excelência acadêmica e pela visão
empreendedora incentivada pela FIAP, é entregar uma solução que não seja
apenas um software, mas uma ferramenta de transformação social em larga
escala.

================================================================================
                         REFERÊNCIAS BIBLIOGRÁFICAS
================================================================================

AGÊNCIA BRASIL. Número de lares com insegurança alimentar grave cai 19,9% no
Brasil. Agência Brasil, 2025. Disponível em: <https://agenciabrasil.ebc.com.br/>
direitos-humanos/noticia/2025-10/numero-de-lares-com-inseguranca-alimentar-
grave-cai-199-no-brasil. Acesso em: 25 mar. 2026.

BRASIL AGRO. Governo suspende linhas de crédito do Plano Safra por falta de
recursos. Brasil Agro, 20 fev. 2025. Disponível em: <https://www.brasilagro>.
com.br/conteudo/governo-suspende-linhas-de-credito-do-plano-safra-por-falta-
de-recursos.html. Acesso em: 25 mar. 2026.

BRAZIL ECONOMY. O agro não sofre por falta de crédito, mas pelo custo cada
vez mais alto do dinheiro. BrazilEconomy, fev. 2026. Disponível em: https://
brazileconomy.com.br/opiniao/2026/02/o-agro-nao-sofre-por-falta-de-credito-
mas-pelo-custo-cada-vez-mais-alto-do-dinheiro/. Acesso em: 25 mar. 2026.

COMPRE RURAL. Alerta de satélite passa a bloquear crédito rural e inverte
ônus da prova no campo. Compre Rural, 21 fev. 2026. Disponível em: https://
<www.comprerural.com/alerta-de-satelite-passa-a-bloquear-credito-rural-e->
inverte-onus-da-prova-no-campo/. Acesso em: 25 mar. 2026.

CONFEDERAÇÃO DA AGRICULTURA E PECUÁRIA DO BRASIL (CNA). Suspensão de
contratações do Crédito Rural Subvencionado no PAP 2024–2025. CNA Brasil,
12 fev. 2026. Disponível em: <https://www.cnabrasil.org.br/publicacoes/>
suspensao-de-contratacoes-do-credito-rural-subvencionado-no-pap-2024-2025.
Acesso em: 25 mar. 2026.

FIAP. Manual de Atividade do Trabalho de Conclusão de Curso (TCC). FIAP,
[s.d.]. Disponível em: <https://www.fiap.com.br/wp-content/themes/fiap2016/>
documents/institucional/manual-de-atividades-de-conclusao-de-curso.pdf.
Acesso em: 25 mar. 2026.

FIAP. Global Solution — Repensando hoje as profissões do amanhã. FIAP,
[s.d.]. Disponível em: <https://www.fiap.com.br/graduacao/global-solution/>.
Acesso em: 25 mar. 2026.

FRENTE PARLAMENTAR DA AGROPECUÁRIA (FPA). Nota oficial: suspensão do Plano
Safra 24/25. Agência FPA, 19 fev. 2025. Disponível em: <https://agencia>.
fpagropecuaria.org.br/2025/02/20/nota-oficial-suspensao-do-plano-safra-24-25/.
Acesso em: 25 mar. 2026.

GAZETA DO POVO. Governo Lula suspende Plano Safra por falta de recursos e
atraso no Orçamento. Gazeta do Povo, 20 fev. 2025. Disponível em: https://
<www.gazetadopovo.com.br/agronegocio/lula-suspende-plano-safra-falta-recursos->
atraso-orcamento/. Acesso em: 25 mar. 2026.

GOVERNO FEDERAL. Brasil volta ao menor patamar de fome da história. Governo
Federal / SECOM, 2025. Disponível em: <https://www.gov.br/secom/pt-br/>
acompanhe-a-secom/noticias/2025/10/brasil-volta-ao-menor-patamar-de-fome-da-
historia. Acesso em: 25 mar. 2026.

GOVERNO FEDERAL. Brasil atinge menor patamar de pessoas em situação de fome
da história. Governo Federal / MDS, 2025. Disponível em: <https://www.gov.br/>
mds/pt-br/noticias-e-conteudos/desenvolvimento-social/noticias-desenvolvimento
-social/brasil-atinge-menor-patamar-de-inseguranca-alimentar-da-historia.
Acesso em: 25 mar. 2026.

GOVERNO FEDERAL. Brasil reduz a insegurança alimentar em mais de 2,2 milhões
de domicílios. Governo Federal / Secretaria Geral, 2025. Disponível em:
<https://www.gov.br/secretariageral/pt-br/noticias/2025/outubro/brasil-reduz-a>
-inseguranca-alimentar-em-mais-de-2-2-milhoes-de-domicilios. Acesso em: 25
mar. 2026.

IBGE. Fome atinge 6,48 milhões de pessoas no Brasil, menor nível em 20 anos.
G1 — Globo, 2025. Disponível em: <https://g1.globo.com/economia/noticia/2025/>
10/10/ibge-fome-brasil-pesquisa-pnad-inseguranca-alimentar-alimentos-2024.
ghtml. Acesso em: 25 mar. 2026.

IPEA. ODS 2 — Fome Zero e Agricultura Sustentável. IPEA, [s.d.]. Disponível
em: <https://www.ipea.gov.br/ods/ods2.html>. Acesso em: 25 mar. 2026.

NAÇÕES UNIDAS NO BRASIL. Sustainable Development Goal 2: Fome Zero e
Agricultura Sustentável. ONU Brasil, [s.d.]. Disponível em: https://
brasil.un.org/pt-br/sdgs/2. Acesso em: 25 mar. 2026.

OBSERVAVIX. ODS 2: Fome Zero e Agricultura Sustentável — Detalhes do
Objetivo. ObservaVIX, [s.d.]. Disponível em: <https://observavix.vitoria.es>.
gov.br/objetivo/2. Acesso em: 25 mar. 2026.

SOCIEDADE NACIONAL DE AGRICULTURA (SNA). Satélite passa a influenciar
liberação de crédito rural e gera preocupação no campo. SNA, 9 mar. 2026.
Disponível em: <https://sna.agr.br/satelite-passa-a-influenciar-liberacao-de->
credito-rural-e-gera-preocupacao-no-campo/. Acesso em: 25 mar. 2026.

UNESCO. Educação para o desenvolvimento sustentável na escola: ODS 2, fome
zero e agricultura sustentável. UNESCO, [s.d.]. Disponível em: https://
unesdoc.unesco.org/ark:/48223/pf0000375077. Acesso em: 25 mar. 2026.

================================================================================
              INSTRUÇÕES DE FORMATAÇÃO (NÃO INCLUIR NO DOCUMENTO FINAL)
================================================================================

Ao transpor este texto para Word/PDF, aplicar as seguintes configurações:

  — Margens: Superior e Esquerda = 3 cm; Inferior e Direita = 2 cm
  — Fonte do texto principal: Arial, tamanho 12
  — Fonte de citações longas, notas e legendas: Arial, tamanho 10
  — Espaçamento entre linhas: 1,5
  — Alinhamento: Justificado
  — Títulos de capítulo: Negrito, maiúsculas, tamanho 12 ou 14
  — Subtítulos: Negrito, tamanho 12
  — Paginação: Canto superior direito, a partir da Introdução (capa e
    resumo não são numerados, mas contam na sequência)
  — Citações: Sistema autor-data (ABNT NBR 10520)
  — Referências: ABNT NBR 6023
  — Cada capítulo deve iniciar em nova página
  — Nome do arquivo de entrega:
    DaviSilva_RM571722_fase1_PBL.docx (ou .pdf)
