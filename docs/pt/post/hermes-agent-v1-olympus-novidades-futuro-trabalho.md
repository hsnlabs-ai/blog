---
title: "Hermes Agent acaba de lançar versão 1.0 com interface reformulada e novos recursos"
date: "2026-12-08"
category: Future of Work
tags:
  - future-of-work
  - hermes-agent
  - openclaw
  - agent-harness
  - always-on-agents
  - ai-agents
  - enterprise-ai
keywords:
  - hermes agent
  - hermes agent v1.0.0
  - hermes agent olympus release
  - hermes agent atualizacao novidades
  - openclaw
  - hermes desktop
  - agentes autonomos
  - futuro do trabalho
  - hugo s nascimento
description: "Novidades do Hermes Agent v1.0.0 The Olympus Release: novo visual, acesso remoto ao computador, prompt caching, subagentes e impacto no futuro do trabalho."
author: Hugo S. Nascimento
image: assets/images/posts/hermes-agent-v1-olympus-release-openclaw-future-of-work/cover.webp
canvas_banner: true
---

*Tempo de leitura: 8 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Lançado em 8 de dezembro de 2026 pela Nous Research, o Hermes Agent v1.0.0, batizado de The Olympus Release, consolida mais de 22.110 commits, 5.345 pull requests mesclados e 2.300 contribuidores desde a versão 0.23.0. Como early adopter que começou no OpenClaw desde o primeiro dia, analiso aqui o que mudou na versão 1.0.0 e por que a minoria que já opera com agentes pessoais hoje está abrindo uma distância difícil de alcançar no futuro do trabalho.*

Eu sou um early adopter teimoso. Comecei a usar o **OpenClaw** logo no começo do projeto, quando quase todo mundo ao redor ainda tratava agentes locais de terminal como curiosidade de fim de semana. Aquilo mudou a minha vida operacional e, sendo bem honesto, hoje eu não vivo mais sem um agente autônomo rodando ao meu lado.

A minha aposta para o futuro do trabalho é direta: em poucos anos, nenhum profissional de conhecimento vai conseguir trabalhar sem um agente pessoal conectado aos próprios arquivos, mensageiros e sistemas. Hoje, porém, ainda é uma minoria muito pequena dos trabalhadores que usa esse tipo de infraestrutura no dia a dia.

O lançamento do **Hermes Agent v1.0.0**, conhecido como **The Olympus Release**, em 8 de dezembro de 2026, marca exatamente a transição dessa tecnologia de ferramenta experimental para um ambiente feito para permanecer ligado o tempo inteiro na rotina real de trabalho.

---

## Do OpenClaw ao Hermes

Como contei recentemente em um <a href="https://www.linkedin.com/in/hugosoaresnascimento/">post no LinkedIn</a> ao comparar o Hermes Agent da Nous Research com agentes proativos de mercado, a primeira vez que fiquei realmente intrigado com agentes contínuos foi observando o sistema ainda rudimentar de heartbeat do OpenClaw. A ideia de um agente que não espera você abrir uma aba para perguntar algo, mas acorda em ciclos próprios para conferir pendências, já apontava o que viria depois.

Na prática, quando levei esse aprendizado para os nossos projetos na Eva People e na <a href="https://hsnlabs.ai/">hsnlabs</a>, onde acumulamos mais de um milhão de interações entre humanos e agentes em clientes corporativos como Deloitte, Santander, Softplan e Caju, percebi que o segredo nunca está em deixar um modelo queimando tokens sem parar. No artigo <a href="/blog/pt/post/agentes-always-on-arquitetura-orientada-eventos/">Arquitetura Agêntica Always-On: Agentes 24h Sem Desperdício de Tokens</a>, mostrei como essa ilusão de presença contínua depende de event inbox, timers duráveis, memória persistente e controle de saída.

É exatamente essa maturidade que o Hermes Agent v1.0.0 traz para a mesa do usuário individual e de times técnicos no desktop, na nuvem e no terminal.

---

## Novo visual e nomes

A manchete visual da versão 1.0.0 é a reformulação completa do **Hermes Desktop** e do **Webapp**, agora ativada por padrão. A interface ganhou uma barra de navegação única com acesso direto a **Chats**, **Agents**, **Connections**, **Hermes Market**, **Library**, **Routines** e **Settings**, além de barra lateral agrupada por máquina, agente e projeto e suporte a visualização dividida em qualquer tela. Quem preferir o layout clássico pode voltar com um clique em **Settings → Appearance**.

Para quem já usava versões anteriores, a atualização exibe uma tela de boas-vindas chamada **Hermes got a new look** com setas ligando cada termo antigo ao novo destino no workspace. Caso você tenha fechado essa tela e queira reencontrá-la para explorar ou capturar imagens, basta clicar no ícone de sino **Notifications** na barra lateral esquerda e selecionar **Open introduction**.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/hermes-agent-v1-olympus-release-openclaw-future-of-work/hermes-v1-got-a-new-look.webp" alt="Tela Hermes got a new look do Hermes Agent v1.0.0 mostrando as cinco mudanças de nome com setas de transição" width="1440" height="980" loading="lazy">
  <figcaption class="editorial-caption">Tela Hermes got a new look no Hermes Desktop v1.0.0: cada seta mapeia os nomes antigos da arquitetura clássica para os novos destinos do workspace redesenhado.</figcaption>
</figure>

A tabela abaixo resume as cinco mudanças de nomenclatura trazidas pela atualização:

| Nome anterior | Novo nome no v1.0.0 | Papel dentro do workspace |
| :--- | :--- | :--- |
| **Sessions** | **Chats** | Conversas organizadas abaixo do agente que as executou |
| **Profiles** | **Agents** | Especialistas isolados com memória, regras e ajustes próprios |
| **Artifacts** | **Library** | Repositório unificado do que seus agentes produzem |
| **Cron jobs** | **Routines** | Tarefas agendadas que entregam resultados na nova Inbox |
| **Gateways** | **Machines** | Máquinas locais, servidores SSH ou instâncias na Hermes Cloud |

Para novos usuários ou instalações limpas, o aplicativo abre com a tela **Welcome to Hermes**, que já apresenta o fluxo orientado a delegação de tarefas em **Chats**, **Agents**, **Connections** e **Routines**.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/images/posts/hermes-agent-v1-olympus-release-openclaw-future-of-work/hermes-v1-welcome-screen.webp" alt="Nova tela inicial Welcome to Hermes no Hermes Desktop v1.0.0 com barra lateral unificada" width="1440" height="980" loading="lazy">
  <figcaption class="editorial-caption">Tela inicial Welcome to Hermes na versão 1.0.0: navegação única entre Chats, Agents, Connections, Hermes Market, Library e Routines.</figcaption>
</figure>

Vale um aviso prático para o público brasileiro: a interface gráfica do **Hermes Desktop** ainda não possui tradução para português nesta versão, trazendo nove idiomas empacotados como inglês, espanhol e francês, enquanto o catálogo `locales` da linha de comando já conta com tradução em português.

---

## Principais novidades técnicas

Mais importante do que o redesenho visual é o que mudou embaixo do capô para transformar o Hermes em um sistema que permanece ativo sem exigir vigilância constante:

1. **Agente remoto operando seu computador local:** um agente rodando na Hermes Cloud, em um servidor SSH ou em URL remota agora pode rodar comandos no terminal, ler ou editar arquivos e interagir com a tela da máquina onde o Desktop está aberto. O recurso nasce desligado por segurança e é ativado em **Settings → Machines → Your computer** com modo **Ask every time**, que exige aprovação em cartão no chat e remove chaves de API dos comandos enviados.
2. **Máquinas na nuvem descobertas sozinhas:** ao entrar com a conta Nous, todas as máquinas da **Hermes Cloud** aparecem automaticamente na aba **Machines** sem precisar colar URLs nem tokens, permanecendo em suspensão até serem abertas. Também chegou a migração completa em **Settings → Backup & Transfer** e via `hermes cloud transfer` no terminal.
3. **Execução contínua e reinício educado:** novas instalações passam a iniciar o serviço em segundo plano no login do sistema. Canais de mensageria ligam em segundos sem derrubar o gateway, e atualizações aguardam o término das respostas em curso antes de reiniciar, salvo quando o usuário força parada imediata com `hermes update --force`.
4. **Prompt caching com ciclo gerenciado:** ativado por padrão em `prompt_caching.cache_ttl: auto`, o Hermes mede o relógio de expiração do provedor, mantém o cache aquecido apenas enquanto isso custa menos do que reenviar o contexto e compacta chats ociosos antes de o cache vencer. Subagentes irmãos também passam a compartilhar cache em modelos OpenAI e Claude.
5. **Subagentes resilientes a quedas:** processos paralelos interrompidos por reinício, falha ou limite de uso podem ser retomados exatamente no mesmo diretório e histórico via `delegate_task` com `action="continue"` ou de forma automática com `delegation.auto_resume: true`. O teto fixo de 250 passos foi removido por padrão, e execuções paralelas em Git worktrees mostram a lista de branches e o estado dos pull requests.
6. **MCP em uma tela e conexões autorrecuperáveis:** os comandos `/mcp` e `hermes mcp`, junto com a página **Connections** no Desktop, permitem ligar ou desligar ferramentas individuais ao vivo e autenticar servidores via OAuth para Google, Microsoft Entra e monday.com.
7. **Grupos multi-máquina e Routine Inbox:** chats em grupo passaram a rodar no gateway, aceitando bots distribuídos em computadores diferentes, exibindo cartões de progresso dos colegas e enviando resultados de rotinas agendadas para uma **Inbox** com contagem de não lidos.
8. **Trava contra entregas autônomas sem humano:** execuções disparadas sozinhas por rotinas, webhooks ou Kanban bloqueiam automaticamente merges, releases e pushes para `main` por padrão. No navegador embutido, senhas vêm do cofre do Hermes, Bitwarden ou 1Password, enquanto códigos OTP em Slack ou Discord são digitados em formulário privado invisível para o modelo.
9. **Novos modelos e núcleo mais leve:** os seletores já trazem **Gemini 4 Neon, Hydrogen e Carbon**, **GPT-6.2 Astra e Sol** com opção de 900K de contexto no Codex e **Claude Mythos 5.2** com `/fast` e 1M de contexto. Cada chamada envia cerca de 2.600 tokens a menos em definições de ferramentas, edições em Python e TypeScript passam por verificação de tipos em ~20 ms com `ty` e `tsrs`, e o catálogo saltou de 1.051 para 2.918 plugins, sendo 20 deles verificados por fabricantes.

---

## O que isso prova no trabalho

Nos últimos artigos que publiquei aqui no blog e na newsletter <a href="https://www.linkedin.com/newsletters/agentes-x-a-gente-7397999984089935872">[Agentes] x [a Gente]</a> no LinkedIn, hoje com mais de 1.670 assinantes, venho defendendo três teses sobre como agentes mudam a carreira e a operação corporativa. O lançamento do Hermes Agent v1.0.0 confirma todas elas no código.

Primeiro, como expliquei no artigo <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>, também adaptado recentemente para o LinkedIn, **agente é igual a modelo somado ao harness**. O salto do Hermes 1.0 não veio da troca de pesos de um LLM, mas da engenharia ao redor: gerenciamento econômico de prompt cache, compactação antes da perda de contexto, persistência de subagentes em worktrees e isolamento de segredos fora do alcance do modelo.

Segundo, a explosão para quase três mil plugins e conectores mostra o abismo entre produtividade individual e perímetro corporativo. No meu notebook pessoal, plugins e skills multiplicam velocidade. Já dentro de empresas com ERPs e dados regulados pela LGPD, como alertei em <a href="/blog/pt/post/deepseek-harness-e-a-armadilha-dos-plugins-em-2027/">DeepSeek Harness e a armadilha dos plugins em 2027</a>, importar extensões sem catálogo assinado, AI-BOM e sandbox efêmera cria um risco grave de cadeia de suprimento.

```mermaid
flowchart LR
    A["1. Uso Pessoal Early Adopter<br>OpenClaw Heartbeat e Terminal Local"] --> B["2. Workbench Individual v1.0.0<br>Hermes Desktop, Routines e Cache Auto"]
    B --> C["3. Escala Corporativa Governada<br>Sandbox Efemera, Alçada e Assinatura no CPF"]
```

Terceiro, existe um motivo pelo qual o próprio Hermes 1.0 passou a bloquear pushes para a branch `main` em turnos sem humano assistindo. Nos artigos <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a> e <a href="/blog/pt/post/quando-agente-ia-erra-qual-cpf-responde/">Responsabilidade em Agentes de IA: Quem Responde Quando Dá M****?</a>, mostrei que autonomia sem dono identificável gera passivo jurídico. E quando a empresa empurra o harness sem envolver quem opera a área e sem dividir o ganho, como detalhei em <a href="/blog/pt/post/sabotadores-silenciosos-harness-agentico-lastro-cpf/">Sabotadores silenciosos da IA agêntica</a>, o time boicota a adoção.

Para o profissional individual, o recado é igualmente claro. No texto inaugural <a href="/blog/pt/post/o-fenomeno-high-ic/">O Fenômeno High IC: Produtividade e Equipes Enxutas</a>, mostrei que especialistas capazes de comandar agentes entregam trabalho de ponta a ponta sem depender de camadas burocráticas de alinhamento. Quem domina um ambiente como o OpenClaw ou o Hermes Agent hoje pertence à pequena minoria que já opera nesse novo patamar, muito antes de isso virar requisito básico na maioria das mesas.

---

## Encontro ao vivo

Se você quer sair da teoria e ver como essa arquitetura sai do uso pessoal para sistemas reais em produção no Brasil, faço um convite direto. No dia **16 de dezembro de 2026, das 19h00 às 20h30**, vou conduzir o <a href="https://luma.com/b027bwp8?utm_source=blog_hsnlabs&utm_medium=article&utm_campaign=hermes_agent_v1&utm_content=pt_meetup01">AI Agents Hub Brasil | Meetup #01</a> ao vivo, gratuito e focado exclusivamente em quem constrói e decide sobre agentes em produção.

Vou abrir a noite compartilhando aprendizados práticos colocando agentes no ar desde 2023 com mais de um milhão de interações reais, acompanhado por cases técnicos de campo de Ednaldo Souza, Ygo Leite e Iago Santos, além das cinco apostas de engenharia para 2027 e o caminho para a certificação LCAE da LangChain.

As vagas são controladas com aprovação no Luma. <a href="https://luma.com/b027bwp8?utm_source=blog_hsnlabs&utm_medium=article&utm_campaign=hermes_agent_v1&utm_content=pt_meetup01">Garanta sua inscrição no Meetup #01</a> e acompanhe também as edições da newsletter <a href="https://www.linkedin.com/newsletters/agentes-x-a-gente-7397999984089935872">[Agentes] x [a Gente]</a> no LinkedIn.

---

## Perguntas sobre o Hermes

### O que é o Hermes Agent?

O Hermes Agent é um framework open source de agente autônomo desenvolvido pela Nous Research que roda no terminal, em aplicativo desktop nativo, no painel web e integrado a mensageiros como Telegram, Discord, Slack e WhatsApp, suportando mais de vinte provedores de modelos.

### O que mudou no Hermes Agent v1.0.0?

A versão 1.0.0, chamada The Olympus Release, estreou novo layout padrão no Desktop e Webapp, renomeou cinco áreas centrais como Sessions para Chats e Cron jobs para Routines, liberou acesso autorizado do agente na nuvem ao computador local, ativou cache automático de prompt, trouxe subagentes resilientes a quedas e ampliou o catálogo para 2.918 plugins.

### O Hermes Desktop tem português?

Não na interface gráfica do aplicativo Desktop nesta versão 1.0.0, que empacota nove idiomas liderados pelo inglês. Já os arquivos de tradução do terminal em `locales` possuem suporte em português.

### Como atualizar para a versão 1.0.0?

Em instalações gerenciadas via código-fonte, basta executar `hermes update` no terminal ou usar o controle de atualização no próprio Hermes Desktop. Atenção especial para integrações via webhook, pois o cabeçalho antigo `X-Webhook-Signature` agora retorna erro 401 e exige migração para `X-Webhook-Signature-V2` com `X-Webhook-Timestamp`.

---

## Artigos relacionados

- <a href="/blog/pt/post/agentes-always-on-arquitetura-orientada-eventos/">Arquitetura Agêntica Always-On: Agentes 24h Sem Desperdício de Tokens</a>
- <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>
- <a href="/blog/pt/post/deepseek-harness-e-a-armadilha-dos-plugins-em-2027/">DeepSeek Harness e a armadilha dos plugins em 2027</a>
- <a href="/blog/pt/post/o-fenomeno-high-ic/">O Fenômeno High IC: Produtividade e Equipes Enxutas</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
- <a href="/blog/pt/post/sabotadores-silenciosos-harness-agentico-lastro-cpf/">Sabotadores silenciosos da IA agêntica: coautoria no harness e ganho no CPF</a>
- <a href="/blog/pt/post/matriz-substituicao-bpo/">A Matriz de Substituição de BPO: Métricas Operacionais e Financeiras</a>
