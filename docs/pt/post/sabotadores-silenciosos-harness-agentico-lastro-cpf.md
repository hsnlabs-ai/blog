---
title: "Sabotadores silenciosos da IA agêntica: coautoria no harness e ganho no CPF"
date: "2026-12-07"
category: Future of Work
tags:
  - future-of-work
  - agent-harness
  - ai-governance
  - accountability
  - cpf
  - enterprise-ai
  - incentives
description: "Funcionários viram sabotadores silenciosos quando ficam fora do harness agêntico. Veja como assinatura no CPF e bônus compartilhado viram o jogo."
author: Hugo S. Nascimento
image: assets/images/posts/silent-saboteurs-agent-harness-ownership/cover.webp
canvas_banner: true
tldr: Quando a TI isola o harness da operação, o time não briga. Só deixa o agente sem exceções nem ganho no CPF até o projeto morrer.
tldr_points:
- LangChain subiu o acerto de 52,8% para 66,5% só no harness, mas 29% dos profissionais e 44% da Gen Z sabotam a IA.
- Traga o especialista desde o dia um com assinatura no CPF, trava por mudança e bônus pelo ganho líquido na área.
---

*Tempo de leitura: 7 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

*Contexto: Em mais de um milhão de interações corporativas colocando agentes em produção na Eva People e na hsnlabs, aprendi que os projetos mais caros não travam por burrice do modelo. Travam na segunda-feira em que a engenharia sobe um fluxo sozinha, corta a equipe da área do desenho do sistema e descobre noventa dias depois que ninguém alimentou os casos de borda, ninguém corrigiu as falhas e o time voltou silenciosamente para a planilha.*

Como CEO, defendo uma regra simples que ainda assusta metade das diretorias no Brasil: **no futuro próximo, todo fluxo agêntico em produção terá de ser assinado por um CPF, e o resultado gerado por esse agente precisará entrar na conta da área e dos CPFs que colaboram para fazê-lo funcionar bem**. Sem essa ponte entre responsabilidade e incentivo, a empresa não está construindo automação. Está fabricando sabotadores silenciosos dentro da própria folha de pagamento.

Quase todo conselho trata resistência à IA como problema de comunicação interna ou falta de treinamento em prompt. Esse diagnóstico erra o alvo. O colaborador experiente não sabota um chatbot porque tem medo da tecnologia. Ele trava a evolução do **harness agêntico** porque percebe, com total lucidez econômica, que está sendo convidado a entregar décadas de conhecimento tácito de graça para acelerar um corte na própria diretoria.

---

## O erro de isolar o harness

Na engenharia de agentes atual, um modelo fundacional sozinho não entrega operação corporativa. Como a LangChain formalizou ao definir que agente equivale ao modelo somado ao harness <a href="https://www.langchain.com/blog/the-anatomy-of-an-agent-harness">[1]</a>, toda confiabilidade em produção nasce da camada ao redor dos pesos: instruções de sistema, contratos tipados de ferramentas, arquivos de regras de negócio, travas de verificação e suítes contínuas de avaliação.

Os números comprovam onde mora o ganho real. No benchmark público Terminal Bench 2.0, a LangChain elevou a taxa de sucesso do `deepagents-cli` de 52,8% para 66,5%, saltando de fora do Top 30 para o Top 5 mantendo exatamente o mesmo modelo `gpt-5.2-codex` e alterando apenas o harness <a href="/blog/pt/post/o-que-e-agent-harness-producao/">[2]</a>. O mesmo peso, cercado por contexto certo e ganchos melhores de verificação, muda de patamar operacional.

Dentro de grandes empresas, porém, quase todo programa de IA comete o mesmo erro de origem. A diretoria entrega a construção do harness exclusivamente para um time central de tecnologia ou para uma consultoria externa, longe de quem opera o TOTVS Protheus, o SAP, a mesa de crédito ou a fila de cobrança todos os dias. O time de engenharia domina código e API, mas desconhece as quarenta exceções informais que impedem uma nota fiscal de travar no fim do mês.

Quando essa separação acontece, o resultado aparece nas pesquisas de campo. Levantamento do MIT Technology Review Insights com 300 executivos de dados publicado em outubro de 2026 mostrou que apenas 34% dos projetos de IA agêntica chegam à produção, caindo abaixo de 20% quando a tarefa exige alta precisão <a href="https://neo4j.com/blog/knowledge-graph/mit-agentic-ai-production-leaders/">[3]</a>. Já o grupo seleto de 13% das companhias líderes implanta 61% dos projetos porque equipa o agente com conhecimento semântico, conhecimento procedural e memória episódica da operação real <a href="https://neo4j.com/blog/knowledge-graph/mit-agentic-ai-production-leaders/">[3]</a>.

---

## Como nasce o sabotador silencioso

Existe um abismo entre o funcionário que reclama no corredor e o **sabotador silencioso** dentro de um ciclo agêntico. O sabotador silencioso raramente desliga o servidor ou cria escândalo em reunião. Ele continua batendo a meta diária na aparência, enquanto deixa o harness agêntico passar fome de contexto.

Pesquisa publicada em abril de 2026 pela WRITER em parceria com a Workplace Intelligence, ouvindo 2.400 profissionais e executivos entre Estados Unidos e Europa, expôs essa ruptura: 29% dos funcionários e 44% dos trabalhadores da Geração Z admitem sabotar a estratégia de IA da própria empresa <a href="https://fortune.com/2026/04/08/gen-z-workers-sabotage-ai-rollout-backlash/">[4]</a> <a href="https://www.writer.com/blog/enterprise-ai-adoption-2026">[5]</a>. Do outro lado da mesa, 69% dos executivos ouvidos planejam demissões ligadas à IA e 60% consideram cortar quem se recusar a adotar a tecnologia <a href="https://fortune.com/2026/04/08/gen-z-workers-sabotage-ai-rollout-backlash/">[4]</a>.

Em outubro de 2026, Joshua Gans e Peter Landry formalizaram essa mecânica no estudo 35950 do National Bureau of Economic Research <a href="https://www.nber.org/papers/w35950">[6]</a>. O modelo econômico separa falta de esforço comum de **obstrução silenciosa**: o funcionário mantém sua produtividade visível intacta para evitar demissão imediata, mas deixa exceções sem rótulo, omite o diagnóstico real de falhas e resolve casos críticos em canais paralelos fora do registro do agente <a href="https://aichanging.work/en/blog/nber-w35950-training-your-replacement-worker-incentives-pace-of-automation">[7]</a>. Como a obstrução aparece apenas como estagnação no aprendizado do sistema, ela fica quase invisível no painel da diretoria.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/harness-sabotage-vs-coownership-pt.png" alt="Comparativo entre harness isolado pela TI, extração sob salário fixo e coautoria no harness com assinatura e ganho no CPF" width="1280" height="770" loading="lazy">
  <figcaption class="editorial-caption">Três caminhos organizacionais para a IA agêntica: imposição isolada pela TI perde saber tácito, extração com salário fixo gera obstrução silenciosa e coautoria com resultado no CPF transforma operadores em sócios da evolução do harness.</figcaption>
</figure>

Em operações que acompanho de perto na Faria Lima e em indústrias pelo país, a sabotagem silenciosa do harness toma cinco formas muito concretas:

* **Omissão das regras não escritas:** o especialista sabe exatamente qual combinação de CFOP, cliente especial ou exceção bancária derruba o fluxo, mas não coloca essa regra nos arquivos de instrução nem nos contratos do harness.
* **Rótulos falsos ou vazios na revisão humana:** em vez de corrigir o rastro errado para melhorar os próximos ciclos no LangSmith, o revisor aprova ou rejeita em bloco para cumprir horário, envenenando a base de avaliação descrita no guia de <a href="/blog/pt/post/langsmith-evals-producao-agentes/">avaliações em produção</a>.
* **Canais paralelos fora da telemetria:** quando surge um caso complexo, o analista resolve direto no WhatsApp pessoal ou por ligação sem registrar a decisão no sistema, impedindo o agente de observar a exceção resolvida.
* **Acúmulo defensivo de arquivos antigos:** times deixam manuais desatualizados e planilhas conflitantes dentro do repositório lido pelo harness, gerando degradação de contexto e alucinações fáceis de culpar no modelo.
* **Boicote na evolução semanal:** como ninguém na área ganha nada quando o erro cai de 12% para 1%, nenhum colaborador dedica trinta minutos na sexta-feira para ajustar skills, limites ou ganchos de verificação.

---

## Por que o harness precisa deles

Um erro técnico comum entre CTOs é acreditar que modelos mais inteligentes ou loops automáticos de autoaprendizado vão dispensar a participação contínua da operação. A pesquisa recente prova exatamente o oposto.

Artigo publicado no arXiv em março de 2026 por Raj Navakoti e Saideep Navakoti sobre contexto orientado a demanda mostrou que agentes falham em tarefas corporativas específicas por falta de conhecimento tribal que vive apenas dentro da cabeça das pessoas <a href="https://arxiv.org/abs/2603.14057">[8]</a>. O estudo demonstra que tentar documentar tudo de cima para baixo gera bases inchadas e mortas, enquanto automação pura de baixo para cima não consegue descobrir regras institucionais que nunca foram escritas <a href="https://arxiv.org/abs/2603.14057">[8]</a>. O ganho só converge após vinte a trinta ciclos reais de falha curados junto aos donos da área.

A prática da McKinsey QuantumBlack em mais de cinquenta implantações agênticas chegou à mesma conclusão: colocar agentes em operação se parece muito mais com contratar e treinar um funcionário novo do que implantar software pronto <a href="https://www.mckinsey.com/~/media/mckinsey/business%20functions/quantumblack/our%20insights/one%20year%20of%20agentic%20ai%20six%20lessons%20from%20the%20people%20doing%20the%20work/one-year-of-agentic-ai-six-lessons-from-the-people-doing-the-work_final.pdf">[9]</a>. Sem o especialista do domínio definindo o gabarito de certo e errado, rotulando trajetórias e refinando as fronteiras toda semana, a entrega degenera rápido no que os usuários rejeitam como lixo automático.

Como mostrei na análise sobre <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">o fim do trabalho estável</a>, o papel humano não desaparece quando o software assume cliques repetitivos. Ele sobe de nível para curadoria de regras, leitura de exceções e evolução contínua do harness. Só faz esse trabalho com rigor quem participou da criação do agente desde a primeira semana.

| Camada do harness agêntico | O que só o time da área sabe | Como o sabotador silencioso trava | O que muda com coautoria e CPF |
| :--- | :--- | :--- | :--- |
| **Instruções e skills de domínio** | Exceções tributárias, critérios comerciais e políticas vivas | Entrega manuais antigos e oculta atalhos reais | Time escreve e versiona regras em linguagem de negócio |
| **Contratos MCP e alçadas** | Limites seguros de desconto, crédito e estorno por cliente | Pede travas vagas ou abre exceções fora do fluxo | Titular define tetos numéricos e assina a vigência no CPF |
| **Conjunto de evals e gabaritos** | O que separa resposta mediana de execução aprovada em auditoria | Marca desvios como aceitos para acelerar o fim do turno | Colaboradores curam casos reais ligados à meta da equipe |
| **Ciclo semanal de traces** | Por que o agente hesitou diante de mudança de fornecedor ou norma | Volta para a planilha sem apontar a causa raiz no log | Time revisa falhas porque o ganho do agente conta no próprio bônus |

---

## Assinatura viva no CPF

Envolver funcionários apenas em reuniões consultivas de início de projeto não resolve a governança depois que o agente entra no ar. Em algum momento, o fluxo aprova um pagamento, renegocia uma dívida ou responde a um cliente regulado. Como detalhei em <a href="/blog/pt/post/quando-agente-ia-erra-qual-cpf-responde/">quem responde quando um agente de IA erra</a>, contratos de fornecedores de IA não protegem a empresa em tribunal, e carimbos estáticos assinados meses atrás caem na primeira auditoria.

É aqui que entra a arquitetura que defendo para qualquer corporação séria: **todo fluxo agêntico em produção precisa de um CPF assinando pela sua alçada viva**. Essa delegação nominativa, cuja rotina diária às nove da manhã mapeei em <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">de usuário a gerente de agentes com assinatura no CPF</a>, amarra três camadas concretas no próprio harness:

* **Titularidade clara na operação:** a engenharia responde por sandbox, latência, isolamento de rede e disponibilidade do runtime. Quem responde pelas regras de negócio, limites financeiros e aprovação de versões é o gestor identificado na área que usa o agente.
* **Validade atrelada a código e prompt:** o selo de assinatura no CPF acompanha o hash exato das instruções, skills, ferramentas MCP e versão do modelo. Mudou regra ou subiu prompt novo, o fluxo exige nova conferência antes de rodar sem freio.
* **Cadeia de coautores visível no histórico:** além do CPF titular que aprova a entrada em produção, o repositório e o painel do harness registram cada analista que adicionou um caso de teste, corrigiu uma skill ou fechou uma brecha descoberta em trace real.

Sem assinatura no CPF, o agente vira filho sem pai dentro do organograma. Quando gera margem, ninguém sabe quem merece crédito. Quando quebra uma conta estratégica, a diretoria aponta o dedo para a TI enquanto a operação lava as mãos.

---

## Resultado na área e nos CPFs

Assinatura sem participação no resultado é apenas transferência de risco jurídico para o funcionário. Nenhum profissional racional vai colocar o próprio nome e reputação para sustentar um harness agêntico se cem por cento do ganho financeiro subir direto para o caixa enquanto seu contracheque continua idêntico ou ameaçado.

Gans e Landry provaram no estudo 35950 do NBER que o pagamento fixo premia a obstrução lenta, enquanto um incentivo crível atrelado à entrega remove o bloqueio e acelera a implantação <a href="https://www.nber.org/papers/w35950">[6]</a>. Na minha visão como CEO, a corporação moderna precisa ir além de um prêmio único de entrega do piloto. **O resultado contínuo do agente precisa ser contabilizado na linha de receita ou economia da área e refletir no placar individual dos CPFs que mantêm o harness vivo.**

```mermaid
flowchart LR
    A["1. Especialista da Área<br>Regra Tácita e Caso Real"] --> B["2. Coautoria no Harness<br>Skills, Evals e Limites"]
    B --> C{"3. Assinatura no CPF<br>Alçada e Validade Ativas"}
    C -->|Sem Titular ou Drift| D["Bloqueio Automático<br>Sem Execução em Produção"]
    C -->|Fluxo Autorizado| E["4. Produção e Traces<br>Entrega Auditada em Escala"]
    E --> F["5. Apuração Financeira<br>Meta da Área e Bônus por CPF"]
    F --> A
```

Na prática de gestão, essa contabilização fecha três engrenagens ao mesmo tempo:

1. **P&L da área com unidade digital integrada:** se o departamento de cobrança, jurídico ou fiscal economizou contratos terceirizados mapeados na <a href="/blog/pt/post/matriz-substituicao-bpo/">Matriz de Substituição de BPO</a> ou expandiu receita líquida via fluxo agêntico, esse ganho permanece no resultado atribuído àquela área em vez de ser confiscado no orçamento do trimestre seguinte.
2. **Crédito de coautoria para quem evolui o harness:** cada melhoria verificada em avaliação offline, redução comprovada de falhas em trace ou nova exceção codificada em skill pontua para o CPF colaborador no ciclo de variável, transformando o analista em sócio técnico da eficiência da área e acelerando a transição para o perfil descrito em <a href="/blog/pt/post/o-fenomeno-high-ic/">o fenômeno High IC</a>.
3. **Remuneração vinculada à acurácia e não só a volume:** o bônus ligado ao agente desconta desvios de qualidade, violações de alçada e retrabalho humano, garantindo que o time otimize margem segura dentro do <a href="/blog/pt/post/playbook-c-suite-protecao-margem/">playbook C-suite de proteção de margem</a>.

Quando o funcionário percebe que ensinar o agente não decreta sua demissão, mas multiplica a capacidade de entrega pela qual ele assina e recebe variável, o jogo vira na mesma semana. O analista que ontem escondia a exceção do ERP hoje abre o painel de traces na segunda-feira cedo para caçar os cinco por cento finais de erro do harness.

---

## Como implementar em quatro passos

Para CEOs, CFOs e CTOs que querem eliminar a sabotagem silenciosa antes do próximo ciclo orçamentário, quatro decisões mudam o incentivo da empresa sem esperar reforma trabalhista ou troca de ERP:

1. **Trazer operadores da área desde o primeiro dia do harness:** proíba projetos agênticos desenhados em sala fechada de TI. Todo squad de implantação nasce com engenharia mais um ou dois especialistas da linha de frente escrevendo regras, casos de borda e gabaritos junto ao código.
2. **Institucionalizar a coautoria versionada do harness:** trate instruções de negócio, arquivos de políticas e bases de avaliação como ativos versionados com autoria por CPF identificável, em que contribuições que elevam a taxa de acerto em produção ficam registradas no histórico da pessoa.
3. **Exigir assinatura viva no CPF antes de liberar produção:** nenhum agente entra em escrita real de banco, aprovação financeira ou contato externo sem um CPF titular assinando o escopo atual e renovando a validação diante de mudança de modelo, prompt ou norma.
4. **Publicar regra clara de participação da área e dos CPFs no resultado:** antes de pedir ao time para alimentar o agente com décadas de experiência acumulada, assine o acordo de metas garantindo que ganho líquido de margem, economia de terceiros e redução de perdas contarão no resultado da área e no variável de quem mantém o fluxo saudável.

Empresas continuam tentando comprar velocidade agêntica escolhendo modelos novos a cada trimestre enquanto deixam o fator humano na defensiva. Modelo é commodity que cai de preço todo mês. O ativo difícil de copiar é o harness calibrado todos os dias por profissionais que assinam por ele no CPF e ganham dinheiro junto quando o agente performa bem. Se a sua diretoria quer desenhar essa governança desde a arquitetura inicial no <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a> ou colocar o primeiro fluxo assinado e auditável rodando dentro da própria infraestrutura em cinco dias no <a href="https://hsnlabs.ai/bootcamp/">Agentic Bootcamp™</a>, comece alinhando quem opera com quem colhe o resultado.

---

## Referências e bibliografia

1. <a href="https://www.langchain.com/blog/the-anatomy-of-an-agent-harness">Vivek Trivedy, LangChain Blog: The Anatomy of an Agent Harness, mar. 2026</a>
2. <a href="https://blog.langchain.com/improving-deep-agents-with-harness-engineering">LangChain Blog: Improving Deep Agents with harness engineering, 2026</a>
3. <a href="https://neo4j.com/blog/knowledge-graph/mit-agentic-ai-production-leaders/">MIT Technology Review Insights via Neo4j: Connecting AI agents to enterprise knowledge, out. 2026</a>
4. <a href="https://fortune.com/2026/04/08/gen-z-workers-sabotage-ai-rollout-backlash/">Jake Angelo, Fortune: Gen Z workers who fear AI will take their job are actively sabotaging their company's AI rollout, abr. 2026</a>
5. <a href="https://www.writer.com/blog/enterprise-ai-adoption-2026">WRITER e Workplace Intelligence: Enterprise AI adoption in 2026, abr. 2026</a>
6. <a href="https://www.nber.org/papers/w35950">Joshua S. Gans e Peter Landry, NBER Working Paper 35950: Training Your Replacement: Worker Incentives and the Pace of Automation, out. 2026</a>
7. <a href="https://aichanging.work/en/blog/nber-w35950-training-your-replacement-worker-incentives-pace-of-automation">AI Changing Work: Análise sobre obstrução silenciosa e bônus no estudo NBER 35950, nov. 2026</a>
8. <a href="https://arxiv.org/abs/2603.14057">Raj Navakoti e Saideep Navakoti, arXiv 2603.14057: Demand-Driven Context: A Methodology for Building Enterprise Knowledge Bases Through Agent Failure, mar. 2026</a>
9. <a href="https://www.mckinsey.com/~/media/mckinsey/business%20functions/quantumblack/our%20insights/one%20year%20of%20agentic%20ai%20six%20lessons%20from%20the%20people%20doing%20the%20work/one-year-of-agentic-ai-six-lessons-from-the-people-doing-the-work_final.pdf">McKinsey QuantumBlack: One year of agentic AI: Six lessons from the people doing the work, set. 2025</a>

---

## Artigos relacionados

- <a href="/blog/pt/post/matriz-substituicao-bpo/">A Matriz de Substituição de BPO: Métricas Operacionais e Financeiras</a>
- <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
- <a href="/blog/pt/post/quando-agente-ia-erra-qual-cpf-responde/">Responsabilidade em Agentes de IA: Quem Responde Quando Dá M****?</a>
- <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">O fim do trabalho estável: da reação contra a IA aos fluxos agênticos</a>
- <a href="/blog/pt/post/langsmith-evals-producao-agentes/">LangSmith e evals em produção: como medir agentes antes do erro</a>
- <a href="/blog/pt/post/o-fenomeno-high-ic/">O Fenômeno High IC: Produtividade e Equipes Enxutas</a>
- <a href="/blog/pt/post/playbook-c-suite-protecao-margem/">Playbook C-Suite: Proteção de Margem e Redução de Custos com Software Agêntico</a>
- <a href="https://hsnlabs.ai/bootcamp/">Conhecer o Agentic Bootcamp™ da hsnlabs</a>
