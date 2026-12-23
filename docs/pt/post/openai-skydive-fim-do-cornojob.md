---
title: "OpenAI lança Skydive e declara o fim do cornojob"
date: "2026-12-21"
category: Future of Work
tags:
  - future-of-work
  - openai-skydive
  - computer-use
  - agentic-ai
  - enterprise-ai
  - ai-governance
  - bpo
keywords:
  - openai skydive
  - fim do cornojob
  - computer use openai
  - gpt-6.1 terra
  - futuro do trabalho ia
  - analista de rh ia
  - agentes autonomos desktop
  - hugo s nascimento
description: "O agente em vídeo e voz da OpenAI ataca tarefas repetitivas de tela, aposenta o loop lento de capturas e divide o Analista de RH entre risco e alavancagem."
author: Hugo S. Nascimento
image: assets/images/posts/openai-skydive-end-of-busywork/cover-pt.webp
canvas_banner: true
tldr: O Skydive opera telas sem API a 300 cliques por minuto e encerra o cornojob, mas sem trava no CPF multiplica o erro 26x mais rápido.
tldr_points:
- GPT-6.1 Terra reduz OSWorld 2.1 de 11 para 2 minutos, mas o System Card registrou 6 de 24 falhas ainda reproduzidas.
- Cargos de folha e faturamento comprimem direto, e o Analista de RH se divide entre risco de corte e alçada no CPF.
---

*Tempo de leitura: 9 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Em 14 de dezembro de 2026 no macOS e em 18 de dezembro no Windows, a OpenAI colocou o Skydive no ar para controlar computadores por vídeo contínuo e voz ao vivo. Meses antes, eu já deixava o CUA driver dentro do Hermes Agent clicando em outra máquina da minha rede enquanto ia passar um café. Aqui eu confronto esse salto técnico com os dados da OpenAI, Anthropic, Microsoft e Fórum Econômico Mundial para mapear a tese agridoce sobre os dez cargos corporativos mais expostos e mostrar por que o Analista de RH concentra tanto o risco quanto a alavancagem dessa transição.*

Existe uma fatia enorme do trabalho de escritório que todo mundo faz no piloto automático e ninguém gosta de assumir em voz alta. No Brasil, a gente chama pelo nome certo na copa do escritório: cornojob. É passar três horas copiando linha de planilha para o ERP, conferindo boleto em sistema legado, reagendando reunião em calendário alheio ou triando currículo em portal que não conversa com nada.

Eu já vinha tentando matar essa parte da minha própria rotina antes mesmo da OpenAI aparecer com produto empacotado. Há meses rodo o CUA driver dentro do <a href="/blog/pt/post/hermes-agent-v1-olympus-novidades-futuro-trabalho/">Hermes Agent da Nous Research</a>, deixando o agente operar telas em segundo plano no meu Mac ou em outra máquina ligada na mesma rede privada via Tailscale enquanto eu saía para tomar um café.

Funcionava e já me economizava boas horas por semana, só que parecia operação artesanal. Bastava uma janela demorar meio segundo a mais para carregar e o agente ficava preso tirando foto da tela em câmera lenta. Quando a OpenAI liberou o <a href="https://openai.com/index/meet-skydive/">Skydive</a> no aplicativo do ChatGPT em 14 de dezembro de 2026 para macOS e em 18 de dezembro para Windows, ficou claro que esse gargalo da captura de tela tinha acabado.

---

## Skydive no desktop e preço na API

Na estreia em 14 de dezembro, a OpenAI liberou o Skydive no ChatGPT para macOS aos assinantes do plano Pro fora do Espaço Econômico Europeu, Reino Unido e Suíça, além dos clientes globais do Business Premium. Quatro dias depois, o recurso chegou ao Windows acompanhado de uma campanha de fim de ano que entrega até 60 minutos gratuitos por semana para contas Plus e Business Standard até 2 de janeiro de 2027.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/skydive-entry-point.webp" alt="Botão Open Skydive na barra inferior do aplicativo desktop do ChatGPT para macOS" loading="lazy">
  <figcaption class="editorial-caption">Ponto de entrada do Skydive no aplicativo desktop do ChatGPT: o acesso fica direto na barra inferior, pronto para operar sobre qualquer janela aberta.</figcaption>
</figure>

Por trás dessa interface roda o <a href="https://openai.com/index/introducing-gpt-6-1-terra/">GPT-6.1 Terra</a>, um modelo ajustado especificamente para ler vídeo contínuo, ouvir áudio em tempo real e devolver ações de mouse e teclado sem pausa longa. A OpenAI precificou a API em 1 dólar por milhão de tokens de entrada, 0,05 dólar em cache e 5 dólares na saída.

Esse valor é metade do cobrado pelo GPT-5.6 Terra e deixa cada tarefa cerca de nove vezes mais barata do que rodar um fluxo equivalente no Claude Opus 5.5. Para o CFO que olha linha de OPEX, quando o custo de manter um agente olhando para a tela cai nessa escala, a automação de interface passa a competir direto no orçamento com horas extras, contratos de BPO e operação humana em sistemas fechados que não têm API.

---

## Chamada com tela compartilhada

A diferença entre o que existia antes e o Skydive fica clara para qualquer gestor de RH ou financeiro quando comparada ao suporte remoto do dia a dia.

Os agentes de computador anteriores, como o Operator de janeiro de 2025 e o Codex Computer Use de abril de 2026, funcionavam como alguém tentando ajudar você por mensagens de texto. Você tirava uma foto da tela, mandava no chat, esperava o modelo olhar a imagem, lia a resposta dizendo onde clicar, clicava e tirava outra foto para começar tudo de novo.

Em um teste publicado em 15 de dezembro, a equipe da <a href="https://openagents.org/blog/posts/2026-12-15-openai-skydive-explained">OpenAgents mediu uma tarefa simples de cinco cliques</a> usando o GPT-6.3 Astra nesse formato tradicional. A execução levou 8,0 segundos, com 93% desse tempo queimado esperando imagens e comandos irem e voltarem pela rede.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/skydive-filmstrip-comparison.webp" alt="Diagrama comparando o loop antigo de capturas de tela passo a passo com o fluxo contínuo de vídeo e áudio do Skydive" loading="lazy">
  <figcaption class="editorial-caption">Comparativo oficial da OpenAI: sai o ciclo travado de pedir e enviar captura a cada clique, entra o fluxo contínuo de vídeo e voz ao vivo.</figcaption>
</figure>

O Skydive substitui esse vai e vem de fotos por uma chamada ao vivo com tela compartilhada. Ele recebe um fluxo contínuo de vídeo da tela inteira junto com tokens de áudio da sua voz diretamente no GPT-6.1 Terra. Como assiste ao vídeo sem cortes, o modelo entende a passagem do tempo, sabe esperar uma página pesada terminar de carregar, desenha marcações coloridas sobre os aplicativos e começa a agir antes mesmo de você terminar a frase no microfone.

<figure class="article-editorial-figure landscape">
  <video autoplay loop muted playsinline controls width="100%">
    <source src="../../../assets/videos/posts/openai-skydive-end-of-busywork/01-skydive-calendar-scheduling.mp4" type="video/mp4">
  </video>
  <figcaption class="editorial-caption">Demonstração oficial do Skydive organizando agenda por comando de voz enquanto o usuário acompanha as ações direto na interface.</figcaption>
</figure>

Na prática, o recurso também resolve uma dor que me irritava bastante no CUA rodando em outra máquina: a disputa pelo controle. No Skydive, se o agente começa a entrar na pasta errada ou hesita em um formulário, basta mexer o mouse para retomar o comando na hora ou apertar Esc duas vezes para interromper tudo.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/skydive-apple-mail-overlay.webp" alt="Tela do Apple Mail com indicador do Skydive ouvindo no topo e cartões flutuantes resumindo e-mails na lateral direita" loading="lazy">
  <figcaption class="editorial-caption">Sobreposição visual sobre o Apple Mail: o agente desenha resumos e destaques em tempo real sobre a caixa de entrada sem sair do aplicativo nativo.</figcaption>
</figure>

Em outra demonstração da OpenAI, o agente lê a caixa de entrada do Apple Mail e projeta cartões de resumo ao lado das mensagens sem precisar exportar nada para uma aba de navegador. Quando o operador de backoffice não precisa abrir terminal nem trocar de tela para acionar uma rotina, a barreira de adoção no DP ou no financeiro cai a quase zero.

<figure class="article-editorial-figure landscape">
  <video autoplay loop muted playsinline controls width="100%">
    <source src="../../../assets/videos/posts/openai-skydive-end-of-busywork/02-skydive-mail-triage-overlays.mp4" type="video/mp4">
  </video>
  <figcaption class="editorial-caption">Triagem de mensagens com marcações visuais em tela: o modelo lê o contexto visível e aponta prioridades diretamente sobre o software aberto.</figcaption>
</figure>

Em entrevista ao <a href="https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/">TechCrunch</a>, o pesquisador da OpenAI Hanson Wang detalhou que o Skydive roda 17 vezes mais rápido no modo Default e 26 vezes mais rápido no modo Fastest, alcançando até 300 cliques por minuto.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/techcrunch-skydive.webp" alt="Reportagem do TechCrunch de 14 de dezembro de 2026 destacando a velocidade do Skydive controlado por voz" loading="lazy">
  <figcaption class="editorial-caption">Cobertura do TechCrunch no dia do lançamento registrando o salto de 17 vezes na velocidade operacional em desktop.</figcaption>
</figure>

No benchmark OSWorld 2.1, o tempo médio caiu de cerca de 11 minutos para cerca de 2 minutos mantendo acurácia semelhante, contra uma mediana humana de 1,6 hora.

Tanto o <a href="https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/">MacStories</a> quanto o <a href="https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive">The Verge</a> observaram que o agente ainda espera quando um site ou aplicativo local trava, mas a fluidez em fluxos contínuos mudou a percepção de velocidade.

<figure class="article-editorial-figure landscape">
  <video autoplay loop muted playsinline controls width="100%">
    <source src="../../../assets/videos/posts/openai-skydive-end-of-busywork/04-skydive-code-and-shader-grid.mp4" type="video/mp4">
  </video>
  <figcaption class="editorial-caption">Execução em alta velocidade sobre ambiente visual e código: a percepção contínua de vídeo reduz pausas mortas entre uma instrução e outra.</figcaption>
</figure>

---

## O custo da velocidade

Quem planeja instalar o aplicativo na segunda-feira e cortar metade do backoffice na terça precisa fazer uma conta simples primeiro. Acurácia semelhante em velocidade 26 vezes maior significa que, quando o agente interpreta mal uma instrução, ele espalha o erro 26 vezes mais rápido.

Velocidade sem trava operacional vira multiplicador de retrabalho. Como acompanho há mais de três anos na Eva People e na <a href="https://hsnlabs.ai/">hsnlabs</a>, somando mais de um milhão de interações em empresas como Deloitte, Santander, Softplan e Caju, um clique errado em ERP legado continua exigindo horas da equipe sênior para estornar lançamento contábil, retificar obrigação no eSocial, revisar cálculo de rescisão ou responder cliente ofendido.

Para o CFO que tenta fechar a conta de payback, existe ainda uma pegadinha na franquia de uso. O Skydive consome a mesma cota unificada de ChatGPT e Codex inclusive durante o tempo em que fica apenas escutando o microfone à espera de um comando. No modo Default, o plano Pro 100 e o Business Premium dão 5 horas por semana, o Pro 200 entrega 10 horas por semana e o Pro 500 chega a 25 horas por semana. Já no modo Fastest dentro do mesmo Pro 500, a franquia despenca para 2,7 horas semanais.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/openai-terra-system-card-skydive.webp" alt="Seção 10.1 do Deployment Safety Hub da OpenAI apresentando o Skydive sobre o modelo GPT-6.1 Terra" loading="lazy">
  <figcaption class="editorial-caption">Documentação oficial no OpenAI Deployment Safety Hub detalhando a entrada do Skydive com o modelo GPT-6.1 Terra.</figcaption>
</figure>

Para qualquer CISO, o ponto de veto está no <a href="https://deploymentsafety.openai.com/gpt-6-1-terra/skydive">System Card oficial do Skydive</a>. A OpenAI implementou checagem de segurança em duas camadas e pausa automática antes de ações sensíveis como enviar mensagens ou apagar arquivos, mas os próprios testes de red team expuseram brechas abertas.

Em 400 horas de auditoria, 18 avaliadores encontraram 31 falhas exploráveis. Depois das correções, a OpenAI retestou 24 problemas e 6 continuaram funcionando por completo, além de 2 de forma parcial.

O relatório admite leve regressão em comunicação externa não autorizada e confirma ausência de teste dedicado para prompt injection no fluxo de vídeo. Na prática corporativa, um texto malicioso escondido em um PDF de fornecedor ou em um e-mail aberto na tela entra direto na leitura do modelo, vulnerabilidade irmã dos desvios vistos no <a href="/blog/pt/post/caso-meta-muse-brasil-lgpd-cade-agentes-ia/">estudo de caso do Meta Muse no Brasil</a>.

```mermaid
flowchart LR
    A[Loop antigo por captura<br>8s em cinco cliques e 93% de rede] --> B[Skydive em video e voz<br>GPT-6.1 Terra ate 300 cliques por min]
    B --> C[Sem governanca corporativa<br>Erro rapido, cota gasta e risco de tela]
    B --> D[Com alcada e ontologia<br>High IC e gerente de agentes com CPF]
```

---

## O fosso nas empresas

Mesmo com essas travas de cota e segurança, agentes que enxergam a tela atacam o principal motivo pelo qual a inteligência artificial ainda patina dentro de operações administrativas.

No estudo <a href="https://openai.com/index/modeling-ai-jobs-transition/">AI Jobs Transition Framework</a> e na base <a href="https://openai.com/signals/data-download/">OpenAI Signals</a>, a OpenAI cruzou 923 ocupações cobrindo 152 milhões de empregos nos Estados Unidos. A divisão mostra 18% dos postos em alto risco de automação, 24% em rota de reorganização profunda, 12% em crescimento puxado por IA e 46% com pouca mudança imediata. Somando os dois primeiros grupos, 42% do mercado de trabalho já sente pressão direta de compressão ou redesenho.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/openai-jobs-archetypes-chart.webp" alt="Gráfico da OpenAI mostrando a participação de cada arquétipo de emprego nos EUA: 46% pouca mudança imediata, 24% reorganização, 18% alto risco de automação e 12% crescimento" loading="lazy">
  <figcaption class="editorial-caption">Distribuição dos quatro arquétipos de transição no mercado americano segundo a OpenAI: 42% dos cargos ficam entre alto risco e reorganização.</figcaption>
</figure>

O gráfico mais revelador desse relatório é o do fosso de capacidade, que os economistas chamam de capability overhang. Ele mede a distância entre o que a tecnologia já consegue fazer na teoria e o que as empresas realmente adotam no dia a dia.

Em Operações de Negócios e Finanças, a exposição teórica bate cerca de 93%, mas o uso realizado fica em 28%. Em Apoio Administrativo e Escritório, a exposição teórica chega perto de 89%, contra apenas 17% realizados. Na Gestão, o teto teórico encosta em 90% diante de 16% na prática.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/openai-capability-overhang-chart.webp" alt="Gráfico de barras comparando exposição teórica e exposição realizada por ocupação no estudo da OpenAI" loading="lazy">
  <figcaption class="editorial-caption">O fosso de capacidade por área: quase 70 pontos percentuais de trabalho em finanças, escritório e gestão seguiam represados longe da IA.</figcaption>
</figure>

Cerca de 70 pontos percentuais desse trabalho continuavam represados depois de três anos de modelos generativos porque a rotina das empresas não acontece em uma janela de chat. Ela fica espalhada por dezenas de telas velhas de ERP, guias de banco, sistemas de folha e portais de fornecedores sem integração decente. Quando um agente aprende a olhar a tela em vídeo ao vivo e clicar a 300 ações por minuto, essa falta de API deixa de segurar a automação daqueles fluxos.

No <a href="https://www.anthropic.com/research/economic-index-december-2026-report">Anthropic Economic Index publicado em 15 de dezembro de 2026</a>, trabalhadores entrevistados estimam que a IA já executa 44% das tarefas de forma autônoma, um salto sobre os 36% registrados em abril. Nas indústrias mais expostas, a produtividade acelerou em 6 pontos percentuais ao ano e 84% dos respondentes relatam ganho forte no ritmo de entrega.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-end-of-busywork/anthropic-economic-index-dec2026.webp" alt="Capa do relatório Anthropic Economic Index Undercurrents de dezembro de 2026" loading="lazy">
  <figcaption class="editorial-caption">Relatório Undercurrents do Anthropic Economic Index em dezembro de 2026 apontando salto de 36% para 44% nas tarefas feitas de forma autônoma.</figcaption>
</figure>

Outros três levantamentos apontam na mesma direção: o McKinsey Global Institute calcula que 57% das horas trabalhadas nos Estados Unidos já são tecnicamente automatizáveis e registra alta de sete vezes na busca por fluência em IA; o estudo Working with AI da Microsoft Research mapeia a aplicabilidade prática por ocupação; e o <a href="https://www.weforum.org/publications/the-future-of-jobs-report-2025/2-jobs-outlook">Future of Jobs 2025 do Fórum Econômico Mundial</a> projeta cortes agudos até 2030 nas funções puramente transacionais.

---

## Dez cargos na berlinda

Ao cruzar o AI Jobs Transition Framework da OpenAI com os dados de aplicabilidade da Microsoft Research e as projeções de emprego até 2030 do WEF, o impacto aparece por crachá. O corte pesa na base transacional de baixa elasticidade enquanto o escopo amplia para quem responde por análise, regra de negócio e assinatura técnica.

A tabela abaixo ordena dez funções corporativas centrais, indo da compressão direta de postos até os cargos que ganham alavancagem com agentes de tela:

| Posição e cargo | Arquétipo de transição | Trava humana e elasticidade | Evidência nos relatórios |
| :--- | :--- | :--- | :--- |
| **01. Assistente de Folha e DP** | Compressão direta | Sem trava humana, elasticidade 0,25 | 21,8% de aplicabilidade Microsoft e queda de 18% até 2030 no WEF |
| **02. Entrada de Dados e Faturamento** | Compressão direta | Sem trava humana, elasticidade 0,35 | 31,5% Microsoft, choque líquido de -5,0% na OpenAI e -25% no WEF |
| **03. Assistente Financeiro e Contas a Pagar** | Compressão direta | Sem trava humana, elasticidade 0,38 | 24,4% Microsoft, choque líquido de -2,0% na OpenAI e -18% no WEF |
| **04. Secretariado Executivo e Assistente Administrativo** | Compressão direta | Sem trava humana, elasticidade 0,45 | 26,1% de aplicabilidade Microsoft e retração de 22% no WEF |
| **05. Atendente e Suporte Nível 1** | Compressão direta | Sem trava humana, elasticidade 0,68 | 40,8% Microsoft e 99% das tarefas expostas na OpenAI |
| **06. Analista de Compras e Procurement** | Compressão direta | Sem trava humana, elasticidade de 0,38 a 0,94 | 20,3% a 25,6% Microsoft e classificação de alto risco na OpenAI |
| **07. Analista de RH** | Divisor agridoce em reorganização | Responsabilidade regulatória, elasticidade 0,59 | Assistentes ficam em alto risco com elasticidade 0,29; Especialistas somam 95,6% de exposição e reorganizam |
| **08. Contador e Auditor Corporativo** | Reorganização agridoce | Assinatura fiduciária no CRC, elasticidade 0,55 | 19,5% Microsoft, cargo sênior mantém assinatura enquanto pirâmide júnior comprime |
| **09. Analista Financeiro e de Investimentos** | Alavancagem com IA | Sem trava rígida, elasticidade 1,01 | 27,8% Microsoft, demanda cresce pelo Paradoxo de Jevons quando análise fica barata |
| **10. Gestor de Projetos e Engenheiro de Software** | Alavancagem com IA | Fator relacional e elasticidade de 0,91 a 1,13 | Choque líquido de +4,0% na OpenAI e projeção de +57% para devs até 2030 no WEF |

Nos seis primeiros lugares da lista, a matemática para o CFO é direta. Com elasticidade perto de 0,25 ou 0,38, a empresa não dobra a folha nem triplica o contas a pagar só porque processar cada boleto ficou mais barato.

Na DRE, essa eficiência só vira margem quando substitui despesa já existente, seja em corte de hora extra, redução de contrato de BPO ou não reposição de vaga operacional, em vez de criar mais uma linha de software sem retorno comprovado, como detalhei na <a href="/blog/pt/post/matriz-substituicao-bpo/">Matriz de Substituição de BPO</a> e em <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">o fim do trabalho estável</a>.

Na ponta oposta, onde a elasticidade passa de 1,0, vale o Paradoxo de Jevons. Quando analisar cenários financeiros ou construir software fica dez vezes mais barato, as empresas encomendam muito mais modelos de investimento, produtos digitais e integrações, multiplicando o escopo de quem domina os agentes.

---

## O divisor no RH

A sétima linha da tabela resume o efeito agridoce dessa onda no Brasil porque coloca o Analista de RH exatamente sobre a linha de corte.

Nos microdados da OpenAI, a profissão já aparece partida ao meio. Assistentes de Recursos Humanos caem direto na zona de alto risco de automação, com elasticidade de demanda de apenas 0,29. Já os Especialistas de RH carregam uma exposição teórica de 95,6% de suas tarefas, mas entram no bloco de reorganização com elasticidade de 0,59 e trava por responsabilidade regulatória.

Nas empresas brasileiras que acompanho, quem construiu carreira no RH vivendo de planilha paralela, conferindo ponto manual, agendando entrevista no braço e empurrando currículo dentro da Gupy fica sem margem rápido. Essa rotina é cornojob puro e um agente em tela executa o mesmo caminho por centavos.

Já o profissional de RH e DP que larga o papel de digitador de portal para auditar regras de convenção coletiva, fechar obrigações no eSocial sem erro de cálculo, manejar passivo trabalhista na CLT e comandar uma pequena frota de agentes ganha escala sem empurrar retrabalho nem processo na Justiça do Trabalho para cima da equipe. Ele para de perder a semana inteira triando cadastro e passa a funcionar como um <a href="/blog/pt/post/o-fenomeno-high-ic/">High IC</a> dentro de Gente e Gestão, cobrando precisão dos sistemas enquanto assina pelas decisões que envolvem pessoas e risco legal.

Algo parecido acontece logo abaixo, na oitava posição, com Contadores e Auditores Corporativos. A assinatura fiduciária no CRC protege o titular sênior que valida o balanço e responde perante o fisco, mas comprime a base júnior que antes existia apenas para conciliar extrato e digitar lançamento fiscal.

---

## Governança antes do clique

Agentes de tela baratos pressionam duas frentes ao mesmo tempo dentro das empresas: os contratos de software e a governança de acesso.

Como mostrei no texto sobre <a href="/blog/pt/post/fim-licenciamento-por-usuario-saas-2027/">o fim da cobrança por usuário no SaaS</a>, grande parte dos softwares de RH, compras e financeiro ainda cobra por assento humano esperando que um analista clique em telas por oito horas. Se um agente no desktop opera o sistema em dois minutos a 300 cliques por minuto, o modelo comercial por login entra em colisão direta com a conta do cliente.

Mais urgente do que renegociar licença de SaaS é responder quem paga a conta quando o agente clica no botão errado. Soltar um modelo probabilístico com visão contínua sobre o navegador corporativo e o ERP sem limite de alçada transforma ganho de velocidade em incidente operacional e exposição jurídica.

Na hsnlabs, adotamos um critério objetivo em todo projeto: <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">todo agente em produção precisa ter um CPF assinando por ele</a>. Para passar do teste individual curioso para operação segura em empresa, três travas precisam nascer fora do modelo antes de liberar o acesso à tela:

1. **Perímetro explícito de sistemas e dados:** isolar sessão e credencial para separar o que o agente enxerga na tela do que exige bloqueio, evitando que holerites, CPF, saldos bancários e atestados protegidos pela LGPD trafeguem em vídeo e áudio enviados à nuvem.
2. **Alçada determinística para ações irreversíveis:** nenhuma rescisão gravada no eSocial, pagamento liberado no banco, envio de e-mail externo ou exclusão de registro pode depender da pausa educada de um prompt; a trava precisa existir no fluxo e exigir confirmação humana rastreável.
3. **Ontologia operacional documentada:** antes de deixar um agente clicar por conta própria, a empresa precisa definir em linguagem clara e auditável quais entidades, regras de negócio, limites de alçada e exceções de convenção coletiva governam aquele processo, base que explico no guia sobre <a href="/blog/pt/post/o-que-e-uma-ontologia-para-agentes-ia/">ontologia para agentes de IA</a>.

---

## Aplicação com o Canvas

Antes de sair distribuindo licenças de agentes de tela ou cortando vagas operacionais no susto, lideranças de tecnologia, RH e finanças precisam enxergar onde existe ganho líquido na DRE e onde está o risco trabalhista ou de fraude. Na hsnlabs, mapeamos esses fluxos, os perímetros de dados sensíveis e a divisão de alçada entre humano e máquina usando o <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a>.

É o mesmo método que aplicamos com times executivos em imersões práticas no <a href="https://hsnlabs.ai/bootcamp/">Agentic Bootcamp™</a>, separando o que pode rodar em interface do que exige trava determinística e aprovação humana antes da troca de processo.

---

## Encontro ao vivo

Se você quer discutir como agentes de tela, governança de acessos e novos fluxos de trabalho estão entrando nas empresas brasileiras, participe do próximo encontro mensal da nossa comunidade.

No dia **27 de janeiro de 2027, das 19h00 às 20h30**, conduzirei o <a href="https://luma.com/t340bh4l?utm_source=blog_hsnlabs&utm_medium=article&utm_campaign=skydive_cornojob&utm_content=pt_meetup02">AI Agents Hub Brasil | Meetup #02</a>, ao vivo e gratuito no Luma, reunindo quem constrói e decide sobre agentes corporativos em produção. As vagas passam por aprovação na plataforma.

---

## Perguntas frequentes

### O que é o OpenAI Skydive?

O Skydive é a nova interface de uso de computador lançada pela OpenAI dentro do aplicativo desktop do ChatGPT em dezembro de 2026. Em vez de tirar capturas de tela passo a passo, ele processa um fluxo contínuo de vídeo da tela e áudio ao vivo sobre o modelo GPT-6.1 Terra para clicar, digitar e navegar em aplicativos até 26 vezes mais rápido que o formato anterior.

### Quanto custa rodar o Skydive?

O acesso está incluído no ChatGPT Pro fora do EEE, Reino Unido e Suíça e no Business Premium global, além de uma janela promocional de até 60 minutos semanais grátis para Plus e Business Standard até 2 de janeiro de 2027. A franquia semanal vai de 5 horas no Pro 100 a 25 horas no Pro 500 em modo Default, cai para 2,7 horas semanais no modo Fastest, e a API do GPT-6.1 Terra custa 1 dólar por milhão de tokens de entrada e 5 dólares na saída.

### O Skydive substitui o Analista de RH?

Ele substitui o trabalho repetitivo de preencher planilhas, conferir ponto manualmente e triar cadastros em portais, comprimindo cargos de assistente com baixa elasticidade de demanda. Já os especialistas que assumem decisões de contratação, auditoria de passivo trabalhista e supervisão dos agentes mantêm a alçada humana e ampliam a entrega da área.

### Quais os riscos de segurança em empresas?

O próprio System Card da OpenAI registra que, apesar da checagem em duas camadas e da pausa antes de enviar mensagens ou apagar arquivos, 6 de 24 falhas retestadas continuaram funcionando após correções. O documento também aponta leve regressão em envios externos não autorizados e ausência de avaliação específica para prompt injection oculto no vídeo da tela, deixando o risco de vazamento ou ação indevida sobre quem liberou o acesso sem perímetro nem trava.

---

## Artigos relacionados

- <a href="/blog/pt/post/hermes-agent-v1-olympus-novidades-futuro-trabalho/">Hermes Agent acaba de lançar versão 1.0 com interface reformulada e novos recursos</a>
- <a href="/blog/pt/post/caso-meta-muse-brasil-lgpd-cade-agentes-ia/">Caso da Meta Muse no Brasil: dribles e vácuo da LGPD</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
- <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">O fim do trabalho estável: da reação contra a IA aos fluxos agênticos</a>
- <a href="/blog/pt/post/fim-licenciamento-por-usuario-saas-2027/">O fim da cobrança por usuário no SaaS: quando a IA assume a interface em 2027</a>
- <a href="/blog/pt/post/matriz-substituicao-bpo/">A Matriz de Substituição de BPO: Métricas Operacionais e Financeiras</a>
- <a href="/blog/pt/post/o-fenomeno-high-ic/">O Fenômeno High IC: Produtividade e Equipes Enxutas</a>
- <a href="/blog/pt/post/o-que-e-uma-ontologia-para-agentes-ia/">O que é uma ontologia para agentes de IA</a>
