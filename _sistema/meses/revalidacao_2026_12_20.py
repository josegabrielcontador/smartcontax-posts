from helpers import *

# Revalidação de 20/12/2026: posts pendentes com arte refeita.
POSTS = [

car("2026-12-21", "irpf-socio-organizar", [
    C("Imposto de Renda", "Dentista sócio: comece a organizar o *IR de 2027* agora", "A declaração de 2027 se refere ao que aconteceu em 2026.", "O que separar ainda em dezembro"),
    S("01", "Informes da *clínica*", ["Pró-labore e lucros recebidos em 2026, com os valores de IR retido.", "Peça ao contador o informe de rendimentos da clínica."]),
    S("02", "Atendimentos como *PF*", ["Se você também atende como pessoa física em outro lugar, reúna o carnê-leão e o livro-caixa do ano."]),
    S("03", "Bens e *despesas*", ["Compras e vendas de imóveis, veículos e participações.", "Despesas dedutíveis com saúde, educação e previdência PGBL."]),
    S("04", "Renda *alta*", ["Com a Lei 15.270/2025, rendas totais acima de R$ 600 mil no ano passam a ter imposto mínimo.", "Lucros recebidos da clínica em 2026 entram nessa conta, com exceções na regra de transição para lucros apurados até 2025."], box="Declaração feita com pressa no último mês tem mais chance de cair na malha."),
    A("Organize antes do prazo", "Quanto antes os documentos estiverem reunidos, mais tempo para revisar com calma.", "Envie para o seu sócio"),
], """
A declaração de Imposto de Renda de 2027 se refere ao ano de 2026, e o dentista sócio que organiza tudo em dezembro declara com mais segurança.

Separe os informes de pró-labore e lucros recebidos da clínica, o carnê-leão e o livro-caixa (se você também atende como pessoa física), os informes de bancos e corretoras e as despesas dedutíveis. Para rendas totais acima de R$ 600 mil no ano, a Lei 15.270/2025 criou o imposto mínimo, e os lucros recebidos da clínica em 2026 entram nessa conta, com exceções previstas na regra de transição para lucros apurados até 2025.

Salve e compartilhe com o seu sócio.

#impostoderenda #dentista #irpf #clinicaodontologica #contabilidadeparadentistas
"""),

car("2026-12-28", "cronograma-reforma", [
    C("Reforma Tributária", "O cronograma da Reforma de *2026 a 2033*", "A transição é longa. Saber onde estamos evita decisões precipitadas.", "Linha do tempo em 4 etapas"),
    S("01", "2026: *teste*", ["CBS com 0,9% e IBS com 0,1% destacados nas notas, em caráter de teste.", "Os tributos atuais continuaram valendo normalmente."]),
    S("02", "2027 e 2028: *CBS*", ["A CBS substitui PIS e Cofins e o IPI é zerado para a maioria dos produtos.", "O Imposto Seletivo, sobre itens como veículos, bebidas e cigarros, tem início previsto em 2027, com regras de transição. O IBS segue com alíquota reduzida."]),
    S("03", "2029 a 2032: *transição*", ["ICMS e ISS são reduzidos gradualmente, ano a ano, enquanto o IBS aumenta na mesma proporção."]),
    S("04", "2033: *modelo final*", ["ICMS e ISS deixam de existir.", "O sistema passa a funcionar com IBS, CBS e Imposto Seletivo."], box="Cada etapa exige ajustes em preço, sistemas e regime. O planejamento precisa acompanhar o calendário."),
    A("Salve para consultar ao longo dos anos", "A Reforma vai estar no seu planejamento até 2033.", "Envie para quem precisa entender a transição"),
], """
A Reforma Tributária tem uma transição longa, e saber em que etapa estamos evita decisões precipitadas.

2026 foi o ano de teste. Em 2027 e 2028, a CBS substitui PIS e Cofins, o IPI é zerado para a maioria dos produtos, o Imposto Seletivo, sobre itens como veículos, bebidas e cigarros, tem início previsto em 2027, com regras de transição na Lei 15.588/2026, e o IBS segue com alíquota reduzida. De 2029 a 2032, ICMS e ISS caem gradualmente enquanto o IBS sobe. Em 2033, o modelo final entra em vigor.

Salve para consultar ao longo dos próximos anos.

#reformatributaria #ibs #cbs #impostoseletivo #contabilidade
"""),

img("2027-01-04", "inadimplencia-orcamento", {
    "theme": "white",
    "kicker": "Gestão da clínica",
    "title": "Inadimplência se *evita* antes do tratamento começar",
    "text": "Orçamento assinado, forma de pagamento combinada antes da primeira sessão e atrasos revisados toda semana.",
    "box": "Em tratamentos longos, alinhe as etapas do tratamento ao calendário de pagamento.",
}, """
Em clínica odontológica, boa parte da inadimplência nasce na conversa do orçamento, e não na cobrança.

Três cuidados simples ajudam: orçamento assinado pelo paciente, com valores e condições claros; forma de pagamento combinada antes da primeira sessão; e uma lista dos valores em atraso revisada toda semana, com contato rápido.

Em tratamentos longos, como implante e ortodontia, alinhar as etapas do tratamento ao calendário de pagamento evita que a clínica entregue muito mais do que já recebeu.

Salve e compartilhe com quem cuida da recepção da clínica.

#clinicaodontologica #inadimplencia #gestaodeclinicas #gestaofinanceira #contabilidadeparadentistas
"""),

car("2027-01-11", "4-numeros-semana", [
    C("Gestão da clínica", "4 números que o dono da clínica deve olhar *toda semana*", "Não é preciso ser financeiro para acompanhar o essencial.", "Leva menos de 15 minutos"),
    S("01", "Saldo de *caixa*", ["Quanto há disponível hoje em todas as contas da clínica.", "Compare com o da semana anterior para entender a tendência."]),
    S("02", "Contas a *receber*", ["Cartão a receber, valores a receber de convênios, parcelamentos de tratamento e boletos de pacientes."]),
    S("03", "Contas a *pagar*", ["O que vence nos próximos 30 dias: folha, repasses, laboratório, impostos e aluguel.", "Janeiro concentra os impostos sobre o faturamento de dezembro."]),
    S("04", "Agenda e *faturamento*", ["Quanto a clínica faturou no mês até agora e quanto da agenda está ocupado.", "Compare com a meta e com o mesmo período do mês anterior."], box="Saldo + a receber − a pagar mostra se a clínica fecha o mês no positivo. Esse é o número que evita susto."),
    A("Gestão começa por rotina", "Escolha um dia fixo da semana e reserve 15 minutos para esses quatro números.", "Envie para o sócio da clínica"),
], """
Você não precisa de um relatório de 20 páginas para saber como a clínica está. Quatro números, olhados toda semana, resolvem a maior parte das decisões.

Saldo de caixa, contas a receber (cartão, convênios e parcelamentos), contas a pagar nos próximos 30 dias (folha, repasses, laboratório e impostos) e faturamento com ocupação da agenda. Com esses quatro, você sabe se fecha o mês no positivo e tem tempo de agir se não fechar.

Em janeiro isso é ainda mais importante, porque os impostos sobre o faturamento de dezembro vencem agora.

Salve e reserve 15 minutos fixos na sua semana.

#clinicaodontologica #gestaofinanceira #fluxodecaixa #gestaodeclinicas #contabilidadeparadentistas
"""),
]
