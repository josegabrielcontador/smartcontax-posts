# Revalidação de 20/11/2026: correções após a Resolução CGSN 194/2026, LC 224/2025 e outras.
# Mesmo "tema" sobrescreve as versões de posts1..6. Datas de origem mantidas.
import json
POSTS = json.loads(r"""[
 {
  "date": "2026-11-24",
  "fmt": "C",
  "tema": "sinais-regime-errado",
  "slides": [
   {
    "k": "cover",
    "kicker": "Gestão tributária",
    "title": "5 sinais de que sua clínica pode estar no *regime errado*",
    "sub": "Regime tributário não é escolha para a vida toda.",
    "note": "Se você se identificou com 2 ou mais, vale revisar"
   },
   {
    "k": "c",
    "n": "01",
    "title": "O faturamento *mudou muito*",
    "blocks": [
     "A clínica abriu com uma cadeira e hoje tem três ou quatro.",
     "As faixas do Simples e as bases do Presumido reagem de forma diferente ao crescimento."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "A folha *cresceu ou encolheu*",
    "blocks": [
     "Na odontologia, a relação entre folha e faturamento define o anexo do Simples pelo Fator R.",
     "Contratar ASB ou trocar CLT por parceiros pode mudar o imposto."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "Ninguém olhou a *equiparação*",
    "blocks": [
     "Clínicas que fazem procedimentos podem ter base menor de IRPJ e CSLL no Presumido, se cumprirem os requisitos."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "A margem *não fecha*",
    "blocks": [
     "Agenda cheia, caixa apertado e nenhuma explicação clara.",
     "Imposto é um dos primeiros itens a investigar."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "05",
    "title": "Você não sabe *quanto paga*",
    "blocks": [
     "Se você não sabe qual percentual do faturamento vai para impostos, não consegue saber se esse número é justo."
    ],
    "box": "Para empresas já em atividade, a entrada no Simples em 2027 teve prazo até 15/10/2026. Quem perde a janela só muda no ano seguinte."
   },
   {
    "k": "cta",
    "title": "Revise com antecedência",
    "text": "A escolha do regime vale para o ano inteiro. A análise precisa vir meses antes do prazo, não na véspera.",
    "share": "Envie para um colega dono de clínica"
   }
  ],
  "caption": "Regime tributário escolhido na abertura da clínica e nunca revisado é um dos erros mais comuns que encontramos.\n\nA clínica cresce, a folha muda, a margem aperta, e o enquadramento continua o mesmo. Na odontologia, o Fator R define o anexo do Simples. No Presumido, a equiparação hospitalar pode reduzir a base de IRPJ e CSLL para quem faz procedimentos.\n\nPara empresas já em atividade, a entrada no Simples Nacional em 2027 já encerrou: pela Resolução CGSN 194/2026, a opção foi feita até 15 de outubro de 2026. No Presumido e no Real, a escolha se confirma com o pagamento do imposto do primeiro período de apuração do ano. Em qualquer caso, a análise precisa vir antes do prazo.\n\nSalve e compartilhe com quem precisa fazer essa revisão.\n\n#regimetributario #clinicaodontologica #simplesnacional #lucropresumido #contabilidadeparadentistas"
 },
 {
  "date": "2026-11-26",
  "fmt": "C",
  "tema": "simples-das-ou-por-fora",
  "slides": [
   {
    "k": "cover",
    "kicker": "Simples na Reforma",
    "title": "Ficar no DAS ou recolher IBS e CBS *por fora*?",
    "sub": "Uma decisão nova para empresas do Simples Nacional.",
    "note": "Como pensar a escolha"
   },
   {
    "k": "c",
    "n": "01",
    "title": "No DAS",
    "blocks": [
     [
      "Como funciona",
      "IBS e CBS continuam dentro do recolhimento unificado do Simples."
     ],
     [
      "O efeito no cliente",
      "Quem compra de você aproveita como crédito apenas o valor recolhido no DAS, que tende a ser menor."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "Por fora",
    "blocks": [
     [
      "Como funciona",
      "A empresa continua no Simples para os demais tributos, mas apura IBS e CBS pelo regime regular."
     ],
     [
      "O efeito no cliente",
      "O cliente empresa no regime regular aproveita como crédito o IBS e a CBS destacados na nota."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "Quando faz *sentido*",
    "blocks": [
     [
      "Recolher por fora",
      "Quando a maior parte dos clientes é formada por empresas que aproveitam crédito."
     ],
     [
      "Ficar no DAS",
      "Quando a empresa vende principalmente para consumidor final, como clínicas e varejo."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "O que *considerar*",
    "blocks": [
     "Perfil de clientes, margem, créditos nas compras e custo de controle.",
     "A opção pode ser feita em setembro ou em março e vale no semestre seguinte. Para o 1º semestre de 2027, o prazo foi até 30/10/2026, com cancelamento até 20/12. A próxima janela prevista pelo Comitê Gestor é março de 2027."
    ],
    "box": "Não existe resposta padrão. A decisão depende de simulação com os números da empresa."
   },
   {
    "k": "cta",
    "title": "Simule antes de escolher",
    "text": "A empresa que vende para outras empresas pode perder clientes se não fizer essa conta.",
    "share": "Envie para um empresário do Simples"
   }
  ],
  "caption": "Com a Reforma Tributária, a empresa do Simples Nacional ganha uma escolha nova: manter IBS e CBS dentro do DAS ou recolher esses tributos pelo regime regular.\n\nDentro do DAS, o cliente empresa no regime regular aproveita como crédito apenas o valor recolhido no Simples. Por fora, ele aproveita o IBS e a CBS destacados na nota. Para quem vende para outras empresas, isso pode decidir uma negociação. Para quem vende para consumidor final, como clínicas, ficar no DAS tende a ser mais simples.\n\nA opção pode ser feita em setembro ou em março e vale no semestre seguinte. Para o 1º semestre de 2027, o prazo terminou em 30/10/2026, e quem optou pode cancelar até 20/12/2026, conforme a Resolução CGSN 194/2026. Para o 2º semestre, o Comitê Gestor do Simples Nacional prevê nova janela em março de 2027. A decisão depende de simulação com os números reais.\n\nSalve e envie para um empresário do Simples.\n\n#simplesnacional #reformatributaria #ibs #cbs #planejamentotributario"
 },
 {
  "date": "2026-12-01",
  "fmt": "C",
  "tema": "checklist-dezembro",
  "slides": [
   {
    "k": "cover",
    "kicker": "Planejamento 2027",
    "title": "Checklist de dezembro para a clínica *começar 2027* organizada",
    "sub": "O que fazer agora evita retrabalho e imposto a mais em janeiro.",
    "note": "6 itens para conferir este mês"
   },
   {
    "k": "c",
    "n": "01",
    "title": "Revisar o *regime tributário*",
    "blocks": [
     "Simule Presumido, com e sem equiparação hospitalar, e Real com os números de 2026.",
     "Fora do Simples, a escolha se confirma no primeiro pagamento de IRPJ de 2027. Quem pediu o Simples para 2027, ou IBS e CBS por fora no 1º semestre, pode cancelar até 20/12/2026, de forma irretratável."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "Atualizar o *sistema de notas*",
    "blocks": [
     "Confirme com o fornecedor se o emissor de NFS-e da clínica está preparado para IBS e CBS em 2027."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "Planejar as *retiradas*",
    "blocks": [
     "Defina pró-labore e distribuição de lucros dos sócios para 2027, considerando a Lei 15.270/2025."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "Organizar a *folha*",
    "blocks": [
     "13º, férias e encargos da equipe no caixa de dezembro.",
     "Revise salários e o reajuste previsto na convenção coletiva."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "05",
    "title": "Conferir *licenças e cadastros*",
    "blocks": [
     "Licença sanitária, registro da clínica no CRO, alvará, certificado digital e certidões com validade."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "06",
    "title": "Conciliar *recebimentos*",
    "blocks": [
     "Cartão a receber, convênios, glosas e parcelamentos de tratamento.",
     "O balanço de 2026 depende dessa conferência."
    ],
    "box": "Um dezembro organizado é o que permite um balanço confiável e decisões melhores em 2027."
   },
   {
    "k": "cta",
    "title": "Use como lista de tarefas",
    "text": "Marque cada item ao longo do mês. Os mais urgentes são o regime e o sistema de notas.",
    "share": "Envie para o seu sócio"
   }
  ],
  "caption": "Dezembro é o mês que define como a clínica começa o ano seguinte.\n\nSeis itens para conferir: regime tributário de 2027; sistema de notas preparado para IBS e CBS; retiradas dos sócios; folha de dezembro; licenças, registro no CRO e certificado digital; e conciliação de cartão, convênios, glosas e parcelamentos.\n\nOs dois mais urgentes são o regime e o sistema de notas, porque dependem de decisão antes de janeiro.\n\nSalve como lista de tarefas e compartilhe com o seu sócio.\n\n#clinicaodontologica #planejamentotributario #fechamentodeano #gestaodeclinicas #contabilidadeparadentistas"
 },
 {
  "date": "2026-12-05",
  "fmt": "C",
  "tema": "erros-nota-servico",
  "slides": [
   {
    "k": "cover",
    "kicker": "Erros fiscais",
    "title": "5 erros na *nota fiscal de serviço* que geram problema",
    "sub": "A nota é a principal prova da receita da empresa.",
    "note": "Confira se a sua clínica comete algum"
   },
   {
    "k": "c",
    "n": "01",
    "title": "Código de serviço *errado*",
    "blocks": [
     [
      "O risco",
      "Alíquota de ISS incorreta e informação divergente para o fisco."
     ],
     [
      "O jeito certo",
      "Use o código que corresponde ao serviço efetivamente prestado."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "Nota *sem dados* do tomador",
    "blocks": [
     [
      "O risco",
      "Dificulta a comprovação da receita e a dedução pelo paciente no Imposto de Renda."
     ],
     [
      "O jeito certo",
      "Informe nome e CPF ou CNPJ de quem pagou."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "Valor *diferente* do recebido",
    "blocks": [
     [
      "O risco",
      "Receita declarada diferente do que entrou na conta."
     ],
     [
      "O jeito certo",
      "A nota deve refletir o valor efetivamente cobrado."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "Emitir *fora do prazo*",
    "blocks": [
     [
      "O risco",
      "Nota fora do prazo da prefeitura e receita apurada no período errado, com reflexo no imposto."
     ],
     [
      "O jeito certo",
      "Emita no prazo exigido pelo município, de forma coerente com o regime de apuração da clínica."
     ]
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "05",
    "title": "Deixar de *emitir*",
    "blocks": [
     [
      "O risco",
      "Omissão de receita, infração grave sujeita a multa e cobrança do imposto devido."
     ],
     [
      "O jeito certo",
      "Toda prestação de serviço deve ter nota."
     ]
    ],
    "box": "A Receita recebe das instituições financeiras e de pagamento informações sobre a movimentação dos clientes e pode compará-las com a receita declarada."
   },
   {
    "k": "cta",
    "title": "Nota correta é proteção",
    "text": "Revise como a sua clínica emite notas antes que a fiscalização faça isso.",
    "share": "Envie para quem emite as notas"
   }
  ],
  "caption": "A nota fiscal de serviço é a principal prova da receita da sua empresa, e pequenos erros na emissão geram problemas grandes.\n\nOs cinco mais comuns: código de serviço errado, nota sem os dados do tomador, valor diferente do recebido, emissão fora do prazo e, o mais grave, deixar de emitir. A Receita recebe das instituições financeiras e de pagamento informações sobre a movimentação dos clientes e pode compará-las com a receita declarada.\n\nRevise o processo de emissão da sua clínica.\n\nSalve e envie para quem emite as notas.\n\n#notafiscal #nfse #clinicas #omissaodereceita #contabilidade"
 },
 {
  "date": "2026-12-07",
  "fmt": "C",
  "tema": "simples-x-presumido-clinica",
  "slides": [
   {
    "k": "cover",
    "kicker": "Regime tributário",
    "title": "Simples ou Presumido para a *clínica*?",
    "sub": "Não existe regime melhor. Existe o regime certo para os seus números.",
    "note": "As 4 variáveis que decidem"
   },
   {
    "k": "c",
    "n": "01",
    "title": "Faturamento",
    "blocks": [
     "No Simples, a alíquota sobe conforme a receita dos últimos 12 meses.",
     "No Presumido, o lucro é calculado por percentuais sobre a receita. Desde 2026, a LC 224/2025 aumentou esses percentuais na parte da receita anual acima de R$ 5 milhões."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "Folha e *Fator R*",
    "blocks": [
     "No Simples, a folha pode levar a atividade do Anexo V para o III.",
     "No Presumido, a empresa recolhe 20% de contribuição previdenciária sobre folha e pró-labore, além de outros encargos sobre a folha."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "Equiparação *hospitalar*",
    "blocks": [
     "Clínicas que se enquadram podem reduzir a base de IRPJ e CSLL no Presumido.",
     "Esse benefício não existe dentro do Simples."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "Reforma *Tributária*",
    "blocks": [
     "A partir de 2027, a CBS muda o cálculo no Presumido e a forma como os créditos funcionam.",
     "A comparação feita em anos anteriores precisa ser refeita."
    ],
    "box": "A decisão certa sai de uma simulação com os números reais da clínica, nos dois regimes."
   },
   {
    "k": "cta",
    "title": "Refaça a conta com antecedência",
    "text": "Para 2027, empresas já em atividade optaram pelo Simples até 15/10/2026. Para os anos seguintes, acompanhe o calendário do Comitê Gestor.",
    "share": "Envie para o sócio da clínica"
   }
  ],
  "caption": "Simples ou Presumido? A resposta muda de clínica para clínica.\n\nQuatro variáveis decidem: faturamento, peso da folha e Fator R, possibilidade de equiparação hospitalar e os efeitos da Reforma Tributária a partir de 2027. Uma clínica com folha baixa pode ir para o Anexo V do Simples. Outra, com procedimentos que se enquadram na equiparação hospitalar, pode ter vantagem no Presumido.\n\nCom a CBS em 2027, comparações feitas em anos anteriores precisam ser refeitas. E atenção ao calendário: para 2027, empresas já em atividade fizeram a opção pelo Simples até 15 de outubro de 2026, conforme a Resolução CGSN 194/2026. Empresas em início de atividade seguem prazos próprios. Para os anos seguintes, acompanhe o calendário do Comitê Gestor.\n\nSalve e compartilhe com o sócio da clínica.\n\n#simplesnacional #lucropresumido #clinicas #regimetributario #planejamentotributario"
 },
 {
  "date": "2026-12-26",
  "fmt": "C",
  "tema": "retrospectiva-2026",
  "slides": [
   {
    "k": "cover",
    "kicker": "Retrospectiva",
    "title": "As mudanças fiscais de *2026* que afetam 2027",
    "sub": "Um ano de muitas novidades para empresas e sócios.",
    "note": "5 pontos para ter em mente"
   },
   {
    "k": "c",
    "n": "01",
    "title": "Teste da *Reforma*",
    "blocks": [
     "Em 2026, empresas do regime regular passaram a informar CBS e IBS nas notas, com alíquotas de teste.",
     "Em 2027, a CBS passa a ser cobrada."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "IR sobre *dividendos*",
    "blocks": [
     "A Lei 15.270/2025 criou retenção de 10% de IR quando os lucros pagos pela mesma empresa à mesma pessoa física passam de R$ 50 mil no mês, sobre o valor total."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "Imposto *mínimo* anual",
    "blocks": [
     "Pessoas físicas com renda total acima de R$ 600 mil no ano passaram a ter tributação mínima."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "IR menor na *folha*",
    "blocks": [
     "Pela mesma lei, o IR sobre rendimentos mensais até R$ 5 mil foi zerado, com redução parcial para faixas próximas."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "05",
    "title": "Notas fiscais",
    "blocks": [
     "Os documentos fiscais passaram a exigir novos campos e classificações ligados à Reforma."
    ],
    "box": "Todas essas mudanças afetam o planejamento de 2027: regime, retiradas, folha e sistemas."
   },
   {
    "k": "cta",
    "title": "Use 2026 como base para planejar",
    "text": "O que mudou neste ano define as decisões do próximo.",
    "share": "Envie para o seu sócio"
   }
  ],
  "caption": "2026 foi um ano de mudanças importantes para empresas e sócios.\n\nA Reforma Tributária entrou em fase de teste, com empresas do regime regular informando CBS e IBS nas notas. A Lei 15.270/2025 trouxe retenção de 10% de IR, sobre o valor total, quando os lucros pagos pela mesma empresa à mesma pessoa física passam de R$ 50 mil no mês, imposto mínimo para rendas acima de R$ 600 mil no ano e IR zerado para rendimentos mensais até R$ 5 mil. E os sistemas de notas precisaram se adaptar.\n\nTudo isso pesa nas decisões de 2027.\n\nSalve e compartilhe com o seu sócio.\n\n#retrospectiva2026 #reformatributaria #lei15270 #impostoderenda #contabilidade"
 },
 {
  "date": "2027-01-01",
  "fmt": "I",
  "tema": "2027-comecou-cbs",
  "slide": {
   "theme": "navy",
   "kicker": "Reforma Tributária",
   "big": "2027",
   "bigsize": 220,
   "title": "Desde 1º de janeiro, a *CBS* passou a ser cobrada",
   "text": "PIS e Cofins foram extintos e deram lugar à CBS. O IBS segue com alíquota reduzida em 2027 e 2028.",
   "foot": "EC 132/2023 e LC 214/2025"
  },
  "caption": "Desde 1º de janeiro, a CBS está em vigor. O efeito no caixa depende do regime e da atividade de cada empresa.\n\nPIS e Cofins foram extintos. Fora do Simples, a CBS é apurada pelo regime regular. No Simples, ela passa a integrar o DAS, salvo opção pelo recolhimento por fora. O IBS segue com alíquota reduzida em 2027 e 2028, e ICMS e ISS continuam valendo.\n\nNas próximas semanas, acompanhe aqui como essas mudanças aparecem na prática.\n\n#reformatributaria #cbs #2027 #contabilidade"
 },
 {
  "date": "2027-01-06",
  "fmt": "I",
  "tema": "cbs-clinica-presumido",
  "slide": {
   "theme": "white",
   "kicker": "Clínica no Lucro Presumido",
   "title": "Em 2027, sua clínica troca PIS e Cofins pela *CBS*",
   "text": "Os 3,65% cumulativos dão lugar a um tributo com direito a crédito. Serviços de saúde listados na LC 214/2025 têm redução de 60% na alíquota.",
   "box": "Confira se os serviços da clínica estão corretamente classificados nas notas fiscais."
  },
  "caption": "Para a clínica odontológica no Lucro Presumido, 2027 traz uma mudança direta: PIS e Cofins, que somavam 3,65% sobre a receita sem direito a crédito, dão lugar à CBS.\n\nA CBS funciona com crédito sobre compras e tem redução de 60% para os serviços de saúde listados na LC 214/2025, entre eles a odontologia. Confira com o seu contador a alíquota aplicável em 2027. O enquadramento depende da classificação correta dos serviços na nota.\n\nSalve e compartilhe com o sócio da clínica.\n\n#clinicaodontologica #cbs #lucropresumido #reformatributaria #contabilidadeparadentistas"
 },
 {
  "date": "2027-01-02",
  "fmt": "C",
  "tema": "opcao-simples-setembro",
  "slides": [
   {
    "k": "cover",
    "kicker": "Simples Nacional",
    "title": "Para 2027, a opção pelo Simples *foi antecipada*",
    "sub": "Quem ainda espera janeiro para entrar no regime pode perder o ano inteiro.",
    "note": "O que o Comitê Gestor definiu"
   },
   {
    "k": "c",
    "n": "01",
    "title": "O *prazo* de 2027",
    "blocks": [
     "Pela Resolução CGSN 186/2026, alterada pela Resolução CGSN 194/2026, a opção de empresas já em atividade foi feita entre 1º/09 e 15/10/2026.",
     "A opção vale a partir de 1º de janeiro de 2027."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "02",
    "title": "Não houve *janela em janeiro*",
    "blocks": [
     "Para 2027, não houve período de opção em janeiro para CNPJs já constituídos.",
     "Quem perdeu o prazo em 2026 não entra no Simples em 2027."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "03",
    "title": "IBS e CBS *por fora*",
    "blocks": [
     "Entre 1º/09 e 30/10/2026, a empresa do Simples pôde escolher recolher IBS e CBS pelo regime regular no 1º semestre de 2027.",
     "Para o 2º semestre, o Comitê Gestor prevê nova janela em março de 2027."
    ],
    "box": null
   },
   {
    "k": "c",
    "n": "04",
    "title": "O que *muda* no planejamento",
    "blocks": [
     "A simulação de regime precisa estar pronta bem antes de dezembro.",
     "Para 2028, acompanhe o calendário que o Comitê Gestor definir."
    ],
    "box": "Empresas em início de atividade seguem regras próprias de prazo. Confira o seu caso com o contador."
   },
   {
    "k": "cta",
    "title": "Planeje o regime com antecedência",
    "text": "Para 2027, a decisão de regime saiu do começo do ano e foi para o segundo semestre de 2026.",
    "share": "Envie para quem ainda pensa que o prazo é janeiro"
   }
  ],
  "caption": "Muita gente ainda acredita que a opção pelo Simples Nacional é feita em janeiro. Para 2027, não foi.\n\nPela Resolução CGSN 186/2026, alterada pela Resolução CGSN 194/2026, empresas já em atividade fizeram a opção para 2027 entre 1º de setembro e 15 de outubro de 2026, com efeitos a partir de 1º de janeiro. Não houve período de opção em janeiro para CNPJs já constituídos.\n\nNa prática, o planejamento de regime precisa acontecer bem antes de dezembro. Para 2028, acompanhe o calendário que o Comitê Gestor definir. Empresas em início de atividade seguem regras próprias.\n\nSalve e envie para quem ainda pensa que o prazo é janeiro.\n\n#simplesnacional #regimetributario #planejamentotributario #reformatributaria #contabilidade"
 },
 {
  "date": "2027-01-29",
  "fmt": "I",
  "tema": "presumido-ou-real-primeiro-pagamento",
  "slide": {
   "theme": "orange",
   "kicker": "Lucro Presumido e Real",
   "title": "A escolha entre Presumido e Real se confirma no *primeiro pagamento* do ano",
   "text": "A opção é manifestada com o pagamento da primeira quota do imposto devido no primeiro período de apuração. Depois disso, vale para o ano inteiro."
  },
  "caption": "Para empresas fora do Simples Nacional, a escolha entre Lucro Presumido e Lucro Real não é feita em um formulário. Ela se confirma com o pagamento do IRPJ do primeiro período de apuração do ano, conforme a Lei 9.430/1996: no Presumido, a primeira quota do 1º trimestre; no Lucro Real anual, a estimativa de janeiro.\n\nDepois desse pagamento, a opção vale para o ano inteiro. Por isso, a simulação entre os dois regimes precisa estar pronta antes do primeiro vencimento de IRPJ de 2027.\n\nSe essa conta ainda não foi feita na sua empresa, este é o momento.\n\nSalve e compartilhe com o seu sócio.\n\n#lucropresumido #lucroreal #regimetributario #planejamentotributario #contabilidade"
 }
]""")
