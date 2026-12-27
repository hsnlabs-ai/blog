---
title: "human.md: o limite entre autonomia e aprovação humana"
date: "2026-12-24"
category: Future of Work
tags:
  - future-of-work
  - human-md
  - ai-governance
  - human-in-the-loop
  - agentic-ai
  - enterprise-ai
keywords:
  - human md
  - humans md
  - aprovacao humana ia
  - limites autonomia agentes
  - governanca ia corporativa
  - leveson hsnlabs
  - hugo s nascimento
description: "Arquivos human.md mostram onde a IA deveria parar, mas só travas de sistema impedem cliques sem alçada no ERP, na folha e no caixa."
author: Hugo S. Nascimento
image: assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/cover-pt.webp
canvas_banner: true
tldr: Arquivos human.md expõem onde a IA deve pedir aval, mas 60% das empresas ainda não conseguem parar um agente em erro.
tldr_points:
- AGENTS.md roda em 60 mil projetos, enquanto human.md segue como contrato em texto sem trava de permissão real.
- Kiteworks mostra 59% com revisão humana e 79% sem kill switch, e abandono do revisor responde por 38% das rejeições.
---

*Tempo de leitura: 7 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Nos últimos dez anos construindo software B2B e desde 2023 operando mais de um milhão de interações entre humanos e agentes na Eva People e na hsnlabs em empresas como Deloitte, Santander, Softplan e Caju, vi o mesmo erro se repetir na diretoria. As empresas ligam IA ao ERP, à folha e ao financeiro em dias, mas esquecem de definir onde acaba a autonomia da máquina e começa a assinatura de um executivo.*

Ninguém entrega um cartão corporativo a um analista no primeiro dia de trabalho com um bilhete na mesa pedindo bom senso antes de fechar gastos altos. Sem teto programado no banco e sem bloqueio de categoria no ERP, o bilhete vira só uma sugestão educada na primeira sexta-feira de fechamento.

É exatamente isso que acontece quando a diretoria aprova projetos de IA agêntica sem separar documento de intenção de trava de sistema. O software ganha senha para consultar clientes, montar planilhas, disparar e-mails e baixar títulos, enquanto nenhuma regra dura impede que um erro vire prejuízo real no caixa ou no Departamento Pessoal.

Nos últimos meses, ganhou espaço o termo human.md como resposta para desenhar essa fronteira. Para CEOs, CFOs, COOs e líderes de RH e Operações, entender o valor real desse movimento e o que ele não entrega sozinho evita confundir papel com governança.

---

## O manual na mesa

Para entender o human.md, vale olhar para o formato irmão que invadiu as áreas de tecnologia antes dele. Antes de pensar no executivo que assina pelo negócio, times de engenharia criaram o arquivo AGENTS.md dentro das pastas dos sistemas.

Mantido hoje sob a Agentic AI Foundation ligada à Linux Foundation, o <a href="https://agents.md/">padrão AGENTS.md</a> já orienta mais de 60 mil projetos. Ele funciona como o manual de integração que um novo funcionário recebe na primeira semana: explica onde estão os dados, quais ferramentas usar e como testar a entrega antes de encerrar.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/agents-md-spec.webp" alt="Página oficial do padrão AGENTS.md adotado por mais de 60 mil projetos abertos para orientar agentes em repositórios de código" width="1200" height="750" loading="lazy">
  <figcaption class="editorial-caption">O padrão AGENTS.md consolidou um manual operacional para robôs em mais de 60 mil projetos ligados à Linux Foundation.</figcaption>
</figure>

Movimento parecido aconteceu na web com o arquivo /llms.txt, usado por sites para resumir em texto direto o que modelos de IA devem ler. Dados da BuiltWith apontam mais de 844 mil sites com o arquivo publicado, e o <a href="https://ahrefs.com/blog/what-is-llms-txt/">estudo da Ahrefs em 137 mil domínios</a> mediu 28% de adoção.

Tanto o AGENTS.md quanto o /llms.txt olham só para a máquina: como o sistema funciona e como a IA navega nele. Nenhum dos dois responde ao que tira o sono do CFO ou do VP de RH: quando o agente precisa parar tudo, chamar um responsável nominal e esperar assinatura antes do clique final.

---

## O movimento human.md

Foi dessa lacuna que nasceu a família de iniciativas em torno de human.md e HUMANS.md. Em vez de ensinar o robô a mexer no software, esses documentos buscam escrever em linguagem simples o contrato de atenção e aprovação humana.

O formato mais estruturado dessa frente é a <a href="https://humansmd.dev/">especificação HUMANS.md Draft 0.3</a>, construída sob um lema direto: AGENTS.md é para o sistema, HUMANS.md é para você. Ali ficam registradas regras sobre quando o agente pode decidir escolhas reversíveis sozinho, quando deve agrupar dúvidas não bloqueantes e quando precisa interromper a execução para pedir aval, deixando expresso que preferências não concedem permissões.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/humans-md-spec.webp" alt="Página inicial da especificação HUMANS.md mostrando regras para interrupção, agrupamento de perguntas e escolhas reversíveis" width="1200" height="750" loading="lazy">
  <figcaption class="editorial-caption">A especificação HUMANS.md inverte a lente ao definir regras de interrupção, agrupamento de perguntas e limites para escolhas reversíveis.</figcaption>
</figure>

Em paralelo, o <a href="https://github.com/hehamalainen/Humans.md">protocolo aberto Humans.md no GitHub</a> lista pontos obrigatórios de parada antes de mexer em cobrança, segurança, credenciais ou exclusão de registros, deixando claro que o arquivo é um acordo social e não uma trava técnica. Já projetos como <a href="https://github.com/human-md/human.md">human-md/human.md</a> traduzem fluxos visuais em linguagem de negócio sem código, enquanto <a href="https://github.com/thellmwhisperer/human.md">thellmwhisperer/human.md</a> define horários permitidos e limites de sessão.

O mérito dessa onda é claro: ela tira a discussão de alçada do jargão técnico e obriga a empresa a declarar, em uma página simples, onde acaba a delegação automática e começa o controle humano.

---

## Lembrete não trava conta

Aqui mora o choque de realidade que separa governança real de teatro corporativo. Um arquivo .md em texto puro é um lembrete educado no papel, nunca um controle de acesso.

Se o agente tem permissão aberta no ERP para aprovar nota fiscal ou mexer na folha, um erro de leitura executa a ação mesmo contra o texto. Na análise de logs da Ahrefs com cerca de 38 mil domínios que mantêm um /llms.txt válido, 97% não receberam sequer uma visita em um mês e nenhum grande provedor de IA honra o arquivo de forma oficial.

Os números de produção em 2026 mostram o tamanho desse abismo. Segundo o levantamento de <a href="https://kiteworks.com/cybersecurity-risk-management/ai-agent-data-governance-why-organizations-cant-stop-their-own-ai">governança de dados em agentes de IA da Kiteworks</a>, 59% das empresas dizem ter revisão humana, mas 63% não conseguem impor limites de finalidade ao que o agente faz.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/human-md-the-boundary-between-ai-autonomy-and-human-approval/kiteworks-kill-switch-gap.webp" alt="Análise da Kiteworks de 2026 mostrando que 63 por cento das empresas não impõem limites de finalidade e 60 por cento não param um agente com falha" width="1200" height="750" loading="lazy">
  <figcaption class="editorial-caption">Pesquisa da Kiteworks em 2026 expõe o vácuo operacional: 60% das empresas ainda não conseguem parar um agente em erro e 63% não aplicam limites de finalidade.</figcaption>
</figure>

O freio real também falta na hora crítica: 60% das organizações admitem que não conseguem encerrar rapidamente um agente com mau comportamento, e o <a href="https://www.kiteworks.com/cybersecurity-risk-management/ai-governance-gap-widens-2026/">relatório anual da Kiteworks de 2026</a> mediu em 79% a fatia sem botão automático formal de corte.

Quando o limite mora no papel e não na infraestrutura, a diretoria descobre o rombo só depois que o pagamento saiu. Como detalhamos na mudança de <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">usuário para gerente de agentes com assinatura no CPF</a> e ao analisar <a href="/blog/pt/post/quando-agente-ia-erra-qual-cpf-responde/">quem responde quando o agente de IA erra</a>, responsabilidade exige trava antes do clique.

---

## Fadiga de quem aprova

Ao notar que o texto não segura o risco sozinho, muitos executivos vão para o outro extremo e exigem visto humano em tudo. O resultado não é segurança, e sim aprovação cega em massa.

Dados do <a href="https://arxiv.org/html/2512.04123v1">estudo empírico Measuring Agents in Production no arXiv</a>, da <a href="https://addyosmani.com/blog/agentic-code-review/">análise de Addy Osmani sobre revisão agêntica</a> e da <a href="https://arxiv.org/html/2601.15195">pesquisa de 2026 com 33 mil pull requests escritos por agentes</a> explicam esse colapso. Hoje, 68% dos agentes limitam fluxos a no máximo 10 passos antes de pedir intervenção e 74% dependem da avaliação humana, mas o abandono do revisor respondeu por 38% das rejeições.

Quando um gerente recebe cinquenta pedidos triviais por manhã, a atenção derrete e aprovar vira carimbo automático.

A auditoria interna da Anthropic de dezembro de 2026 em <a href="/blog/pt/post/oito-agentes-por-pessoa-dez-semanas-de-revisao/">oito agentes por pessoa com dez semanas de fila de revisão</a> provou esse limite em escala. Uma única equipe disparou 61.435 pedidos de permissão em um só dia, e em tarefas sem dono definido a adesão voluntária de revisores humanos estacionou abaixo de 3%.

Pedir assinatura em tudo destrói a agilidade e cega quem decide. A saída madura é concentrar a atenção humana só onde o impacto financeiro ou o risco exige decisão de um dono claro, como propomos no <a href="/blog/pt/post/organograma-de-donos-da-ia-na-empresa/">organograma de donos da IA na empresa</a>.

---

## Três faixas de alçada

Para sair do improviso entre soltar o robô sem freio e travar o gestor em cliques diários, o conselho deve aplicar aos agentes a mesma matriz de alçada de cheques e cartões corporativos. Cada ação possível entra em uma de três faixas antes de ir ao ar.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/human-md-autonomy-limits-pt.png" alt="Diagrama mostrando o arquivo human.md entrando na alçada ativa do sistema dividida em Teto Automático, Aprovação Humana e Zona Proibida" width="1200" height="675" loading="lazy">
  <figcaption class="editorial-caption">Arquitetura executiva de alçada: o arquivo em texto declara a intenção, enquanto a trava no sistema separa teto automático, pausa para dono e bloqueio total.</figcaption>
</figure>

A **Faixa 1, Autonomia com teto**, cobre rotinas reversíveis e de baixo valor. O agente consulta dados, concilia lançamentos e rascunha respostas dentro de um limite fechado em reais ou registros, como um fundo fixo de caixa com prestação automática.

A **Faixa 2, Pausa e aprovação nominal**, protege decisões que movimentam dinheiro, mudam preço, alteram contrato de trabalho ou falam com clientes. O sistema monta o dossiê completo, suspende a gravação final e aguarda o aval explícito do dono responsável.

A **Faixa 3, Zona proibida**, fecha acessos que nenhum prompt pode abrir. Exclusão fiscal, troca de permissões administrativas, mudança de conta bancária ou exportação de bases de CPF ficam bloqueadas com permissão zero no código.

<div class="table-responsive">
<table>
  <thead>
    <tr>
      <th>Área</th>
      <th>Faixa 1: Autonomia com teto</th>
      <th>Faixa 2: Pausa e aprovação nominal</th>
      <th>Faixa 3: Zona proibida</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Financeiro</strong></td>
      <td>Conciliar extratos e lançar despesas recorrentes até R$ 2 mil no orçamento</td>
      <td>Liberar pagamento a fornecedor novo ou renegociar prazo acima do teto</td>
      <td>Alterar conta bancária de destino, estornar imposto ou apagar razão</td>
    </tr>
    <tr>
      <td><strong>RH e DP</strong></td>
      <td>Triar currículos, responder políticas e rascunhar escala de férias</td>
      <td>Aprovar cálculo de rescisão, ajuste fora de faixa ou evento crítico</td>
      <td>Trocar conta de salário, demitir sem visto ou exportar folha completa</td>
    </tr>
    <tr>
      <td><strong>Compras</strong></td>
      <td>Cotar itens de rotina e renovar suprimento dentro do contrato vigente</td>
      <td>Fechar aditivo, homologar fornecedor novo ou aceitar reajuste extra</td>
      <td>Pular licitação interna, criar fornecedor ou comprar sem centro de custo</td>
    </tr>
    <tr>
      <td><strong>Atendimento</strong></td>
      <td>Informar status de pedido, atualizar endereço e abrir chamado técnico</td>
      <td>Conceder crédito excepcional, reembolso alto ou resposta jurídica</td>
      <td>Acessar dados de outro cliente, cancelar em lote ou mudar plano</td>
    </tr>
  </tbody>
</table>
</div>

Separar a operação nessas três faixas elimina o risco de acidentes graves e corta o desgaste retratado no estudo sobre o <a href="/blog/pt/post/openai-skydive-fim-do-cornojob/">fim do trabalho repetitivo de conferir telas</a>, mantendo a fila de aprovação saudável enquanto a <a href="/blog/pt/post/frota-de-agentes-vs-headcount-singularidade-organograma-2027/">frota de agentes cresce frente ao quadro humano</a>.

---

## Do papel ao sistema

Um arquivo human.md cumpre papel útil na sala do conselho: coloca CEO, financeiro, jurídico e tecnologia na mesma página em português claro. Mas ele só protege a empresa quando sai do papel e vira trava ativa na porta do ERP, da folha e do banco.

```mermaid
flowchart LR
    A[Arquivo human.md<br>Regra em linguagem simples] --> B[Dono e Alçada<br>Três faixas por processo]
    B --> C{Trava no Sistema<br>Antes de gravar dados}
    C -->|Faixa 1: Teto| D[Execução Automática<br>Registro completo]
    C -->|Faixa 2: Pausa| E[Aval do Dono Nominal<br>Libera ou cancela]
    C -->|Faixa 3: Proibida| F[Bloqueio Total<br>Alerta imediato]
```

Na hsnlabs, levamos essa intenção escrita para a operação viva em três passos. Primeiro, estruturamos donos de processo, faixas de alçada e metas de retorno nos dez blocos do <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a>.

Depois, o <a href="https://hsnlabs.ai/leveson/">Leveson</a> transforma essas faixas em portões reais de aprovação e pausa em tempo de execução sobre ERP, DP e Financeiro, garantindo rastro de auditoria e métricas claras de ROI antes de qualquer gravação crítica. Para times que querem validar o primeiro fluxo governado em poucos dias, conduzimos a prática direta no <a href="https://hsnlabs.ai/bootcamp/">Agentic Bootcamp™</a>.

---

## Perguntas frequentes

### O human.md substitui travas de permissão no ERP e no banco?

Não. Arquivos human.md e HUMANS.md registram em texto quando a IA deve parar e perguntar, mas não bloqueiam cliques se a credencial do sistema estiver aberta. A proteção real exige portões técnicos fora do texto que recusem ações acima da alçada.

### Qual a diferença entre AGENTS.md e human.md?

O AGENTS.md orienta robôs sobre a estrutura de projetos técnicos em mais de 60 mil repositórios da Linux Foundation. Já o movimento human.md vira a lente para o lado humano, definindo limites de interrupção, ritmo de dúvidas e decisões que pedem assinatura de gestor.

### Como evitar que diretores aprovem pedidos de IA sem ler?

Limpando o ruído da fila humana. Ao deixar rotinas reversíveis na Faixa 1 com teto automático e bloquear ações críticas na Faixa 3 direto no código, o executivo recebe apenas aprovações relevantes da Faixa 2 e evita o abandono do revisor que responde por 38% das rejeições.

### Por onde a diretoria deve começar na próxima semana?

Pelos três fluxos mais próximos de caixa, folha ou contrato com cliente. Nomeie um dono por processo, classifique cada ação nas três faixas e valide em teste real se o sistema barra o agente quando o limite é ultrapassado.

---

## Artigos relacionados

- <a href="/blog/pt/post/organograma-de-donos-da-ia-na-empresa/">Organograma de donos da IA na empresa</a>
- <a href="/blog/pt/post/oito-agentes-por-pessoa-dez-semanas-de-revisao/">8 agentes por pessoa e 10 semanas de revisão</a>
- <a href="/blog/pt/post/openai-skydive-fim-do-cornojob/">OpenAI lança Skydive e declara o fim do cornojob</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
- <a href="/blog/pt/post/quando-agente-ia-erra-qual-cpf-responde/">Responsabilidade em Agentes de IA: Quem Responde Quando Dá M****?</a>
- <a href="/blog/pt/post/frota-de-agentes-vs-headcount-singularidade-organograma-2027/">Frota de agentes vs headcount</a>
