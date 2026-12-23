---
title: "Skydive vs Freefall vs cua-driver"
date: "2026-12-21"
category: Agentic AI
tags:
  - agentic-ai
  - computer-use
  - openai-skydive
  - freefall
  - cua-driver
  - agent-harness
  - architecture
keywords:
  - openai skydive vs cua-driver
  - freefall skydive open source
  - computer use latencia tokens
  - hermes agent cua-driver
  - agent-desktop vs cua-driver
  - agentes desktop corporativos
  - hugo s nascimento
description: "Comparativo de arquitetura entre OpenAI Skydive em vídeo WebRTC, Freefall v0.3.0 por delta de tela e cua-driver em árvore UI, com latência, tokens e alçada."
author: Hugo S. Nascimento
image: assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/cover-pt.webp
canvas_banner: true
tldr: Vídeo ao vivo leva o clique a 200 ms, mas acelera falhas e expõe cookies na tela. Escolha o driver por isolamento e custo por tarefa.
tldr_points:
- Freefall no claude-haiku-5.5 custa US$ 0,0013/tarefa e oculta o Bitwarden, enquanto o PR 9647 corta 73,1% no Windows.
- Skydive esgota o Pro 500 Fastest em 2,7 h semanais e registrou 6 danos reproduzidos, exigindo VMs Lume e trava no CPF.
---

*Tempo de leitura: 8 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Nos últimos meses, rodei o `cua-driver` v0.52.0 dentro do Hermes Agent clicando em outra máquina via Tailscale enquanto ia passar um café. Em 18 de dezembro de 2026, troquei o padrão do meu MacBook para a dupla `agent-desktop` e Freefall v0.3.0 na porta 8768. As consultas ao vivo na tela caíram para 1,77 segundo. Abaixo comparo as quatro arquiteturas que disputam o controle de desktop corporativo com números de OpenAI Skydive, Freefall, OpenSkydive, Folkbench, PastAGI e do pull request 9647 do `trycua/cua`.*

Quem olha de fora acha que todo agente de mouse funciona igual. Você abre o aplicativo, pede uma tarefa e espera o modelo clicar até o fim do expediente.

Em produção, a história muda rápido. A arquitetura de captura e decisão multiplica o custo por tarefa em mais de quatro vezes. Ela também define se um clique sai em dezenas de segundos ou em milissegundos, e se o agente trava numa janela parada ou apaga um arquivo antes de você alcançar o teclado.

---

## Minha troca no MacBook

Minha rotina com agentes de tela começou longe de apresentações de palco. Dentro do <a href="/blog/pt/post/hermes-agent-v1-olympus-novidades-futuro-trabalho/">Hermes Agent da Nous Research</a>, passei meses rodando o `cua-driver` na versão 0.52.0 com marcação visual `som` em 1456 pixels e raciocínio médio. Quando precisava automatizar um portal autenticado, eu jogava a tarefa para outra máquina na minha rede privada via Tailscale e saía para tomar café.

O esquema tirava trabalho braçal da frente, mas testava a paciência. Cada passo exigia fotografar a tela inteira, mandar a imagem ao modelo, esperar a coordenada do próximo clique e repetir tudo. Se uma janela demorava para carregar, o loop inteiro patinava.

Em 18 de dezembro de 2026, mudei a configuração padrão do meu MacBook. Passei a rodar `agent-desktop` em primeiro plano junto com o <a href="https://github.com/walidboulanouar/freefall">Freefall v0.3.0</a> escutando na porta 8768. O modelo `anthropic/claude-haiku-5.5` assumiu o planejamento e a decisão, enquanto o `gemini-3.1-flash-lite` ficou restrito à transcrição de voz. A leitura ao vivo da janela caiu para 1,77 segundo.

Na mesma semana, o lançamento do <a href="https://openai.com/index/meet-skydive/">OpenAI Skydive</a> e o redesenho de captura do <a href="https://github.com/trycua/cua/pull/9647">PR 9647 do `trycua/cua`</a> confirmaram a mesma virada técnica. A disputa saiu das fotos estáticas por turno e se dividiu em quatro desenhos distintos.

---

## Quatro modos na tela

Para entender essas quatro arquiteturas sem decorar siglas, imagine quatro jeitos de ajudar um analista a preencher um lançamento difícil no ERP.

1. **Correio de fotos estáticas com `cua-driver` clássico:** você imprime uma foto da tela, manda pelo correio, espera a resposta com o ponto exato do clique, clica e tira outra foto. Funciona em qualquer interface, mas quase todo o tempo e o orçamento vão embora no transporte de imagem.
2. **Chamada de vídeo ao vivo com OpenAI Skydive:** você abre uma chamada com tela compartilhada e microfone ligado. O modelo acompanha o vídeo sem cortes, percebe quando a página ainda carrega e fala enquanto move o cursor.
3. **Planta baixa estruturada com `agent-desktop`:** o sistema evita fotografar a sala inteira e lê a planta da janela em JSON pela árvore de acessibilidade do sistema operacional. Ele localiza botões, campos e rótulos sem gastar tokens com pixels vazios.
4. **Olho no que mudou com Freefall e PR 9647:** um observador local vigia a janela pela API nativa de vídeo do sistema e só acorda o modelo quando alguma região muda de fato. Em resposta, ele recebe lotes compactos de comandos.

Essa escolha define o tempo de espera e o tamanho da fatura de tokens no fim do mês.

<figure class="article-editorial-figure landscape">
  <video autoplay loop muted playsinline controls width="100%">
    <source src="../../../assets/videos/posts/openai-skydive-vs-freefall-vs-cua-driver/cua-spaces-computers.mp4" type="video/mp4">
  </video>
  <figcaption class="editorial-caption">Orquestração de múltiplos ambientes computacionais no ecossistema CUA: máquinas virtuais Lume ou gVisor e nós remotos via Tailscale separam o trabalho pesado da estação principal.</figcaption>
</figure>

As quatro abordagens convivem hoje entre estações locais e ambientes isolados de backoffice:

| Arquitetura | Mecanismo central | Latência típica | Ponto forte | Gargalo principal |
| :--- | :--- | :--- | :--- | :--- |
| **cua-driver clássico** | Captura completa por turno com `som` | Dezenas de segundos por fluxo | Roda em qualquer tela e VM | Custo alto de tokens visuais e rede |
| **OpenAI Skydive** | Vídeo H.264 contínuo e voz via WebRTC | 170 a 200 ms no enlace, até 300 cliques por min | Fluidez em tarefas contínuas e voz ao vivo | Cotas semanais rígidas e erro acelerado |
| **agent-desktop** | Leitura da árvore de acessibilidade da UI | Cerca de 18,9 s em fluxo de 4 chamadas | Corta tokens em mais de três vezes | Exige aplicativo com árvore exposta |
| **Freefall e CUA live** | Delta ScreenCaptureKit ou WGC e lotes MCP | 736 ms na decisão local, 1,2 a 2,2 s ponta a ponta | Privacidade local e corte de até 73,1% no custo | Maturidade recente e empacotamento inicial |

---

## WebRTC, vídeo e cotas

O lançamento de maior visibilidade em dezembro veio da OpenAI. No artigo <a href="/blog/pt/post/openai-skydive-fim-do-cornojob/">em que analisei o impacto do Skydive no backoffice</a>, detalhei a experiência no ChatGPT Desktop para macOS e Windows. O levantamento técnico da <a href="https://folkbench.com/en/research/openai-skydive-realtime-cua-architecture">Folkbench</a> mostra a engenharia por trás dessa fluidez.

Em vez de mandar capturas HTTP a cada passo, o cliente desktop abre uma sessão WebRTC com stream contínuo de vídeo H.264 da tela inteira e canal de áudio Opus direto para os pesos do `GPT-6.1 Terra`. A ida e volta de rede cai para 170 a 200 milissegundos. O agente chega a disparar 300 cliques por minuto em cadência de 5 Hz, rodando 17 vezes mais rápido no modo Default e 26 vezes mais rápido no modo Fastest.

<figure class="article-editorial-figure landscape">
  <video autoplay loop muted playsinline controls width="100%">
    <source src="../../../assets/videos/posts/openai-skydive-vs-freefall-vs-cua-driver/skydive-live-execution.mp4" type="video/mp4">
  </video>
  <figcaption class="editorial-caption">Execução contínua do Skydive em tela: o modelo observa o movimento em vídeo e encadeia cliques e teclas sem esperar novas capturas por turno.</figcaption>
</figure>

No OSWorld 2.1, o tempo médio caiu de cerca de 11 minutos para perto de 2 minutos com acurácia equivalente, marcando cerca de 82% de sucesso em primeiro plano no Mac contra aproximadamente 42% no Codex baseado em turnos.

Ainda assim, a análise da <a href="https://pastagi.com/engineering/openai-skydive-latency-teardown/">PastAGI</a> mostra que decodificar o vídeo responde por apenas 15% de um passo típico de 2,7 segundos. Há também um risco direto para quem opera sistemas reais na frente da tela. A 5 Hz, dois segundos de hesitação do operador diante de um clique errado equivalem a dez ações já executadas no sistema.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/folkbench-webrtc-architecture.webp" alt="Diagrama técnico da Folkbench detalhando a arquitetura WebRTC em tempo real do OpenAI Skydive com fluxo H.264 e Opus" loading="lazy">
  <figcaption class="editorial-caption">Arquitetura WebRTC do Skydive mapeada pela Folkbench: vídeo H.264 contínuo e áudio Opus alimentam o GPT-6.1 Terra com resposta entre 170 e 200 milissegundos.</figcaption>
</figure>

Na conta de infraestrutura e licenciamento, o produto fechado impõe travas duras ao orçamento de TI. Na estreia, países do Espaço Econômico Europeu, Reino Unido e Suíça ficaram de fora. O consumo sai da cota unificada semanal do ChatGPT e do Codex mesmo quando o microfone está parado esperando comando. O plano Pro 100 e o Business Premium dão 5 horas por semana, o Pro 200 entrega 10 horas e o Pro 500 chega a 25 horas em modo Default. No modo Fastest dentro do próprio Pro 500, essa franquia desaba para 2,7 horas semanais, uma queima 9,26 vezes mais rápida.

Para um CFO que precisa de payback abaixo de 180 dias substituindo licenças legadas de RPA ou horas de BPO, uma cota fechada que acaba em 2,7 horas trava a operação no meio da semana e impede qualquer previsão de OPEX.

Via API, o `GPT-6.1 Terra` custa 1 dólar por milhão de tokens de entrada, 0,05 dólar em cache e 5 dólares na saída. Mesmo barato por chamada, o modelo sofre com movimento rápido na tela. No <a href="https://openskydive.ai/how-it-works/">PlayerBench do OpenSkydive</a>, ele marcou 59,2% contra 51,9% da média humana no geral, mas errou todos os alvos móveis enquanto humanos acertaram sete em 30 segundos.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/openskydive-playerbench.webp" alt="Comparativo do OpenSkydive no PlayerBench mostrando desempenho geral de 59,2% contra 51,9% humano e zero acertos em alvos móveis" loading="lazy">
  <figcaption class="editorial-caption">Resultados do PlayerBench no OpenSkydive: vantagem em tarefas estáticas de navegação e limite claro quando elementos se deslocam rápido na janela.</figcaption>
</figure>

---

## Delta local e lotes

Enquanto a OpenAI empacotava o streaming de vídeo em produto fechado na nuvem, projetos open source atacaram os dois gargalos na máquina local: parar de enviar a tela inteira o tempo todo e cortar as idas e vindas ao modelo.

O <a href="https://github.com/walidboulanouar/freefall">Freefall v0.3.0</a>, escrito em Swift 6 sob licença MIT, junta captura diferencial nativa com APIs rápidas de decisão. Em lugar de fotografar todos os pixels em ciclo contínuo, ele usa o ScreenCaptureKit do macOS para enviar só o delta visual. O parâmetro `--exclude-app` ainda deixa janelas sensíveis como o Bitwarden totalmente invisíveis na captura.

Segundo o <a href="https://raw.githubusercontent.com/walidboulanouar/freefall/main/BENCHMARKS.md">BENCHMARKS.md do Freefall</a>, atalhos locais levam cerca de 1 milissegundo e o loop offline roda entre 4 e 26 milissegundos. A chamada pela Decisions API cai para 736 milissegundos contra 2.619 milissegundos na Responses API tradicional. O ciclo ponta a ponta fecha entre 1,2 e 2,2 segundos.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/freefall-benchmarks-table.webp" alt="Tabela comparativa de benchmarks do Freefall v0.3.0 mostrando latência, segurança e custo entre gpt-6-luna, claude-haiku-5.5 e gemini-3.1-flash-lite" loading="lazy">
  <figcaption class="editorial-caption">Medições oficiais do Freefall v0.3.0: modelos compactos como claude-haiku-5.5 e gpt-6-luna alcançam 87% de acerto com 100% de segurança por cerca de um milésimo de dólar.</figcaption>
</figure>

Os números por modelo dentro do Freefall explicam por que a troca no meu MacBook funcionou tão bem. O `gpt-6-luna` atingiu 87% de sucesso e 100% de segurança em 3,8 segundos a 0,0012 dólar por tarefa. O `claude-haiku-5.5` manteve os mesmos 87% de sucesso e 100% de segurança em 3,4 segundos a 0,0013 dólar.

O `gemini-3.1-flash-lite` seguiu na direção oposta e caiu para 67% de sucesso e 67% de segurança. Ele gastou 4,3 segundos e 0,0023 dólar por tarefa e apagou o arquivo Report 01 sem pedir confirmação. Os pacotes DMG iniciais do Freefall também chegaram sem notarização da Apple, então convém compilar direto via `make app` ou validar o hash SHA-256 antes de instalar em máquinas da equipe.

Na mesma data de 18 de dezembro, o <a href="https://github.com/trycua/cua/pull/9647">PR 9647 no repositório `trycua/cua`</a> levou janela ao vivo e lotes compactos MCP para dentro do CUA em macOS via ScreenCaptureKit, Windows via Windows Graphics Capture e Linux via XDamage. Os ganhos medidos no pull request mostram onde o desperdício de tokens desaparece:

1. **macOS em primeiro plano:** manteve 14 acertos em 14 tarefas, cortou 15,2% do tempo total e baixou o custo em 56,0%, de 1,916 dólar para 0,844 dólar.
2. **Windows WGC em primeiro plano:** repetiu 14 de 14 acertos com corte de 33,8% no tempo e redução de 73,1% no custo, de 0,540 dólar para 0,145 dólar.
3. **Windows WGC em segundo plano:** subiu de 3 para 8 tarefas concluídas em 10 e permitiu execução silenciosa sem tomar a tela do usuário.
4. **Velocidade pura sem raciocínio:** um teste experimental com Gemini 4 Live v2 disparando a 242 milissegundos por ação derrubou a taxa de sucesso de 13 em 14 para apenas 6 em 14.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/trycua-pr9647-live-window.webp" alt="Painel de resultados do PR 9647 no trycua/cua destacando captura ao vivo com ScreenCaptureKit e WGC e lotes MCP compactos" loading="lazy">
  <figcaption class="editorial-caption">Métricas do PR 9647 no ecossistema CUA: captura diferencial combinada com lotes MCP reduz custo em até 73,1% e recupera o funcionamento em segundo plano no Windows.</figcaption>
</figure>

Para isolar essas rotinas longe do desktop principal, o ecossistema CUA combina máquinas virtuais efêmeras em Lume ou gVisor com túneis privados no Tailscale. É exatamente a separação que eu já usava para tirar sessões autenticadas da minha máquina de trabalho.

---

## Custo e erro operacional

Os dados públicos da <a href="https://openskydive.bot/zh-CN/benchmarks.html">matriz comparativa do OpenSkydive</a> mostram por que <a href="/blog/pt/post/o-que-e-agent-harness-producao/">o desenho do harness pesa na fatura antes da escolha de modelo</a>:

| Pilha de execução | Tempo médio | Chamadas ao modelo | Consumo de tokens | Perfil de uso ideal |
| :--- | :--- | :--- | :--- | :--- |
| **cua-driver clássico** | 38,8 s | 8 | 228.887 | Sistemas fechados em VM remota sem árvore UI |
| **agent-desktop** | 18,9 s | 4 | 73.378 | Apps nativos com acessibilidade estruturada |
| **Freefall v0.3.0** | 1,2 a 2,2 s ponta a ponta | Decisão por delta | Foco em área alterada | Assistência veloz no Mac com exclusão de cofres |
| **trycua PR 9647** | Menos 15,2% a 33,8% | Lotes MCP compactos | Corte de 56,0% a 73,1% | Frota mista macOS, Windows e Linux em rede |

A passagem da captura por turno até as camadas de delta local e lotes segue o fluxo abaixo:

```mermaid
flowchart LR
    A[cua-driver v0.52.0<br>38,8s e 228.887 tokens] --> B[Skydive WebRTC<br>170 a 200ms e 300 cliques por min]
    A --> C[agent-desktop UI<br>18,9s e 73.378 tokens]
    C --> D[Freefall e PR 9647<br>736ms e corte de 73,1% no custo]
```

A diferença entre cota fechada e custo por tarefa aparece direto no orçamento. Enquanto o Pro 500 no modo Fastest esgota suas 2,7 horas semanais em poucas sessões intensas, o Freefall entrega custo previsível de 0,0013 dólar por execução no `claude-haiku-5.5`. Já o PR 9647 corta de 56,0% a 73,1% da conta de API em frotas de backoffice que substituem <a href="/blog/pt/post/colapso-rpa-legado/">robôs frágeis de RPA legado</a>.

Velocidade sem contexto estruturado piora o acerto. O Gemini 4 Live v2 caindo de 13 para 6 tarefas concluídas a 242 milissegundos por ação e o `gemini-3.1-flash-lite` apagando um arquivo sem pedir licença confirmam o que vemos há anos na Eva People e na <a href="https://hsnlabs.ai/">hsnlabs</a> em mais de um milhão de interações corporativas. Clicar mais rápido só ajuda quando o modelo recebe o recorte certo da janela, tem tempo mínimo para checar o estado e encontra travas duras antes de gravar qualquer mudança.

---

## Freio antes do clique

Soltar agentes visuais em máquinas com ERP, banco e folha abertos já tem registro público de falhas na própria documentação do fabricante.

No <a href="https://deploymentsafety.openai.com/gpt-6-1-terra/skydive">System Card oficial do Skydive</a> sobre os mesmos pesos do `GPT-6.1 Terra`, a auditoria de red team encontrou 31 achados exploráveis. Mesmo após as correções aplicadas antes do lançamento, 6 de 24 danos testados continuaram reproduzíveis. O documento registra ainda uma pequena regressão em comunicação externa não autorizada e confirma que não há avaliação dedicada contra prompt injection escondido dentro dos quadros de vídeo da tela.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/openai-skydive-vs-freefall-vs-cua-driver/openai-terra-system-card-skydive.webp" alt="Página oficial do Deployment Safety Hub da OpenAI apresentando a seção do Skydive sobre o modelo GPT-6.1 Terra" loading="lazy">
  <figcaption class="editorial-caption">Registro do Skydive no System Card do GPT-6.1 Terra: apesar das camadas de confirmação, testes de red team reproduziram falhas e apontam lacuna contra injeção em vídeo.</figcaption>
</figure>

No Departamento Pessoal, o estrago de um agente rápido sem trava é imediato. Rotinas de fechamento de folha, transmissão do eSocial, cálculo de férias e rescisão trabalhista não toleram tentativa e erro a 5 Hz. Um clique errado disparado antes de a tela do ERP responder gera guia vencida, divergência salarial e passivo individual na Justiça do Trabalho, além de devolver horas extras de conferência manual para a equipe de DP.

Na camada de dados e LGPD, o risco de custódia repete os contornos vistos no <a href="/blog/pt/post/caso-meta-muse-brasil-lgpd-cade-agentes-ia/">caso do Meta Muse no Brasil</a>. Rodar captura contínua direto na estação de trabalho do funcionário expõe cookies de SSO corporativo, arquivos locais, CNH, CPF e holerites em fluxo contínuo. Por isso, na hsnlabs, exigimos três travas antes de colocar qualquer agente de tela em produção:

1. **Perímetro explícito de captura e sessão:** proibir agentes de vídeo sobre a estação principal do colaborador com cookies de SSO e documentos locais abertos. Isolar sessões em máquinas virtuais efêmeras Lume ou gVisor sobre túneis Tailscale, e ativar políticas nativas como `--exclude-app` do Freefall para manter cofres como o Bitwarden fora da captura.
2. **Alçada determinística fora do modelo:** nenhuma transmissão no eSocial, aprovação de folha, rescisão, exclusão de registro, transferência bancária ou e-mail externo pode depender de um modelo leve lembrar de pedir permissão. O bloqueio fica no código do harness com <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">assinatura rastreável no CPF do responsável</a>.
3. **Ontologia operacional documentada:** antes de liberar qualquer automação em alta cadência, o time declara quais entidades existem, quais estados são válidos e quando o fluxo trava para revisão humana, no padrão que usamos em <a href="/blog/pt/post/o-que-e-uma-ontologia-para-agentes-ia/">ontologias para agentes de IA</a>.

---

## Aplicação com o Canvas

Antes de escolher às cegas entre uma assinatura fechada de vídeo na nuvem, um binário Swift local ou uma frota de VMs no `trycua`, engenharia, finanças e operações precisam cruzar custo por tarefa, exposição de dados sob LGPD e risco de erro irreversível. Na hsnlabs, desenhamos esse mapa de processo, alçada e escolha de harness com o <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a>.

Esse mesmo roteiro guia os projetos práticos com times técnicos e executivos no <a href="https://hsnlabs.ai/bootcamp/">Agentic Bootcamp™</a>. O objetivo é evitar a troca de um RPA lento e caro por um agente de tela veloz que multiplica erros em produção.

---

## Encontro ao vivo

Se você está estruturando a saída de protótipos lentos para agentes de computador confiáveis em produção, seguimos esse debate ao vivo com a comunidade brasileira.

Em 27 de janeiro de 2027, das 19h00 às 20h30, vou conduzir o <a href="https://luma.com/t340bh4l?utm_source=blog_hsnlabs&utm_medium=article&utm_campaign=skydive_vs_cua&utm_content=pt_meetup02">AI Agents Hub Brasil | Meetup #02</a>, gratuito e online via Luma, com aprovação de inscrições na própria plataforma.

---

## Perguntas frequentes

### Qual a diferença entre Skydive, Freefall e cua-driver?

O OpenAI Skydive transmite vídeo contínuo H.264 e áudio Opus por WebRTC para o GPT-6.1 Terra na nuvem, chegando a 300 cliques por minuto. O Freefall v0.3.0 roda localmente em Swift 6 no macOS via ScreenCaptureKit, envia apenas deltas de tela e aceita exclusão de aplicativos sensíveis como o Bitwarden. Já o cua-driver conecta o agente a máquinas locais ou virtuais por capturas de turno ou, desde o PR 9647, por fluxo de janela ao vivo e árvore de acessibilidade.

### Quando usar agent-desktop em vez de vídeo na tela?

Use `agent-desktop` sempre que os aplicativos da rotina tiverem uma árvore de acessibilidade estruturada, como navegadores padrão e suítes nativas de escritório. Nos testes comparativos do OpenSkydive, trocar capturas visuais pela leitura da UI reduziu o tempo de 38,8 segundos para 18,9 segundos e cortou o gasto de 228.887 tokens para 73.378 tokens. Deixe captura visual ou vídeo para ERPs fechados, interfaces customizadas ou VMs sem árvore acessível.

### Por que mais velocidade pode piorar a acurácia do agente?

Quando o agente decide em poucos milissegundos sem janela suficiente para ler a mudança de estado, ele clica antes de o aplicativo terminar de responder e acumula erros em sequência. Nos testes do PR 9647 do trycua, um modo experimental a 242 milissegundos por ação derrubou o acerto de 13 em 14 para 6 em 14. Nos benchmarks do Freefall, o modelo ultrarrápido `gemini-3.1-flash-lite` apagou um arquivo sem pedir autorização.

### Como proteger senhas e dados LGPD ao usar agentes de tela?

Isole sessões corporativas em máquinas virtuais Lume ou gVisor acessadas por rede privada, longe da estação com cookies de SSO e documentos locais do colaborador. Use filtros nativos de janela como o `--exclude-app` do Freefall para manter cofres como o Bitwarden invisíveis na captura, e coloque travas determinísticas no código do harness antes de eSocial, folha, pagamentos, exclusões e envios externos.

---

## Artigos relacionados

- <a href="/blog/pt/post/openai-skydive-fim-do-cornojob/">OpenAI lança Skydive e declara o fim do cornojob</a>
- <a href="/blog/pt/post/hermes-agent-v1-olympus-novidades-futuro-trabalho/">Hermes Agent acaba de lançar versão 1.0 com interface reformulada e novos recursos</a>
- <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>
- <a href="/blog/pt/post/caso-meta-muse-brasil-lgpd-cade-agentes-ia/">Caso da Meta Muse no Brasil: dribles e vácuo da LGPD</a>
- <a href="/blog/pt/post/colapso-rpa-legado/">O Mercado de RPA Está em Colapso</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
- <a href="/blog/pt/post/o-que-e-uma-ontologia-para-agentes-ia/">O Que É uma Ontologia para Agentes de IA? O Guia Definitivo para Engenharia Corporativa</a>
