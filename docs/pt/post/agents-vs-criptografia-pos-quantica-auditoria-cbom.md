---
title: "Agents vs. criptografia pós-quântica: auditoria de código legado com CBOM"
date: "2026-12-02"
category: Agentic AI
tags:
  - agentic-ai
  - criptografia-pos-quantica
  - cbom
  - auditoria-codigo
  - enterprise-ai
description: "Como agentes em modo somente leitura auditam código legado com CycloneDX CBOM para mapear chaves vulneráveis antes dos prazos pós-quânticos."
author: Hugo S. Nascimento
image: assets/images/posts/agents-vs-post-quantum-cryptography-cbom-auditing/cover.webp
canvas_banner: true
tldr: Migrar para criptografia pós-quântica trava na cegueira de inventário, não na matemática. Agentes mapeiam CBOM e humanos aprovam chaves.
tldr_points:
- NIST IR 8547 torna RSA e ECDSA obsoletos após 2030, e a EO 14412 fixa prazos mandatórios entre 2030 e 2031.
- Agentes em modo somente leitura geram inventário CycloneDX CBOM para regras determinísticas e revisão humana de PRs.
---

*Tempo de leitura: 8 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

No início de dezembro de 2026, nove gigantes de tecnologia que disputam mercado entre si assinaram o mesmo comunicado público pedindo aceleração imediata na migração para criptografia pós-quântica <a href="https://startups.com.br/ciberseguranca/em-acao-conjunta-big-techs-fazem-apelo-por-criptografia">[1]</a> <a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">[2]</a>. A lista inclui Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI e Oracle <a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">[2]</a>.

Na hsnlabs, nosso foco é engenharia de sistemas agênticos em produção, não consultoria de cibersegurança. Mesmo assim, esse movimento expõe um caso prático direto para times de software: usar agentes de auditoria em modo somente leitura para resolver o maior gargalo dessa transição, que está menos na matemática avançada e mais na falta de inventário sobre o que roda dentro do código legado.

## O alerta de dezembro e a era pós-IA

O comunicado conjunto seguiu uma sequência coordenada de notas oficiais em Washington. A Casa Branca, por meio do ONCD, junto com a NSA e a CISA, confirmou que modelos de fronteira resolveram problemas matemáticos complexos ligados a sistemas criptográficos após divulgação responsável feita por empresas de IA <a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities">[3]</a>.

A imprensa americana detalhou que versões internas do Claude, da Anthropic, ajudaram a identificar um atalho teórico na matemática de reticulados associada aos padrões ML-KEM e ML-DSA <a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">[6]</a>. Especialistas independentes e os próprios órgãos americanos esclareceram que o achado não representa risco prático imediato ou generalizado contra a criptografia atual <a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities">[3]</a> <a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">[6]</a>.

Ainda assim, o aviso técnico PP-26-4956 e o comunicado de 2 de dezembro da NSA reforçam um problema já ativo hoje: adversários praticam a coleta imediata de dados cifrados para decifragem futura <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">[4]</a> <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5]</a>. O CEO da Cloudflare, Matthew Prince, resumiu o recado ao afirmar que o mercado não deve ignorar nem subestimar o alerta, sugerindo que já vivemos uma era pós-IA <a href="https://startups.com.br/ciberseguranca/em-acao-conjunta-big-techs-fazem-apelo-por-criptografia">[1]</a> <a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">[6]</a>.

## Prazos concretos em código e infraestrutura

Para quem mantém sistemas corporativos, o debate deixou de ser teórico porque existem datas formais publicadas. Nos Estados Unidos, a Ordem Executiva 14412 estabeleceu metas mandatórias para ativos federais críticos: substituição para estabelecimento de chaves pós-quânticas até 31 de dezembro de 2030 e atualização de assinaturas digitais até 31 de dezembro de 2031, alcançando fornecedores governamentais já em 2030 <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7]</a>. A própria Cloudflare antecipou sua meta interna total para 2029 e já protege mais de dois terços do tráfego de navegadores com criptografia pós-quântica <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7]</a>.

No plano técnico, o NIST publicou em 27 de outubro de 2026 o relatório final NIST IR 8547, consolidando a transição a partir dos padrões FIPS 203 para ML-KEM, FIPS 204 para ML-DSA e FIPS 205 para SLH-DSA <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a>. O documento torna obsoletos os algoritmos clássicos RSA, ECDSA, EdDSA, DH e ECDH após 2030 e os proíbe formalmente após 2035 <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a>. Em paralelo, o guia da NSA para a suíte CNSA 2.0 exige ML-KEM-1024, ML-DSA-87 e adoção de TLS 1.3 híbrido conforme a RFC 10024 <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5]</a>.

## Cegueira de inventário supera a teoria matemática

Quem já herdou um parque de microsserviços com mais de cinco anos conhece a trava real. Nenhuma equipe de engenharia falha por desconhecer a matemática de reticulados. As empresas travam por pura cegueira de inventário.

Ninguém consegue listar de cabeça em quais repositórios antigos, arquivos Terraform, balanceadores de carga, certificados TLS internos, rotinas de emissão de tokens JWT ou dependências transitivas de terceiros ainda moram chaves RSA de 2048 bits ou curvas elípticas ECDH sem rotação. Não por acaso, o primeiro dos três passos imediatos recomendados pela NSA é justamente construir um inventário completo de dependências criptográficas, antes mesmo de avaliar risco ou iniciar qualquer remediação <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">[4]</a>.

Sem um mapa estruturado dos ativos e de seus donos, o esforço de migração vira caça manual às escuras, repetindo o mesmo erro que vemos ao tentar conectar automações sem <a href="/blog/pt/post/como-construir-ontologia-enterprise-do-zero/">construir uma ontologia enterprise do zero</a>. Primeiro você precisa saber o que existe, onde roda e quem responde pelo serviço.

## Engenharia de auditoria em modo somente leitura

É aqui que a engenharia assistida por agentes ajuda sem prometer autonomia mágica. Em vez de deixar um modelo editar código criptográfico sensível por conta própria, desenhamos um pipeline em que agentes operam estritamente em modo somente leitura para descobrir, classificar e estruturar evidências.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/pqc-cbom-auditor-agent-pipeline-pt.png" alt="Pipeline de auditoria criptográfica assistida por agentes mostrando coleta somente leitura em repositórios e infraestrutura, geração de inventário OWASP CycloneDX CBOM, cruzamento determinístico contra prazos NIST IR 8547 e EO 14412, e porta de aprovação humana para rotação de chaves e TLS 1.3 híbrido RFC 10024" loading="lazy">
  <figcaption class="editorial-caption">Caso prático de engenharia assistida por agentes: varredura em modo somente leitura gera o inventário CycloneDX CBOM, regras determinísticas cruzam prazos e qualquer alteração em produção passa por aprovação humana explícita.</figcaption>
</figure>

A arquitetura separa a leitura feita pelo modelo, o formato aberto de inventário, as regras determinísticas e a aprovação humana.

### Isolamento de leitura e disparo por eventos

O agente auditor nunca recebe credenciais de escrita em repositórios nem acesso a cofres de chaves privadas. Seguindo a disciplina de <a href="/blog/pt/post/isolamento-perimetro-mcp-contratos-dados/">isolamento de perímetro com contratos MCP</a> e de um <a href="/blog/pt/post/o-que-e-agent-harness-producao/">agent harness robusto em produção</a>, os conectores expõem apenas árvores de código, arquivos de infraestrutura como código, manifestos de dependências e metadados públicos de certificados.

Para evitar varreduras caras rodando sem critério, o fluxo segue uma <a href="/blog/pt/post/agentes-always-on-arquitetura-orientada-eventos/">arquitetura orientada a eventos always-on</a>. O agente permanece em repouso e acorda apenas quando um pull request altera bibliotecas criptográficas, um novo pacote entra no registro interno ou um certificado se aproxima da janela de renovação.

### Inventário padronizado em CycloneDX CBOM

Texto livre em relatório de auditoria não escala e morre na caixa de entrada. Por isso, a saída obrigatória do agente auditor é um artefato estruturado no padrão aberto OWASP CycloneDX CBOM, introduzido na versão 1.6 e ratificado como norma ECMA-424 <a href="https://cyclonedx.org/capabilities/cbom">[9]</a>.

O CBOM registra de forma legível por máquina cada algoritmo encontrado, tamanho de chave, protocolo TLS, rotina de assinatura JWT, arquivo de origem e dependência de terceiro. Com esse contrato padronizado, repositórios escritos em Python, Go, Java ou Node passam a falar a mesma língua de inventário.

### Regras determinísticas e aprovação humana

Classificar risco regulatório não é tarefa para palpite de LLM. Depois que o agente emite o documento CBOM, um motor determinístico de regras cruza cada componente mapeado contra os cortes oficiais do NIST IR 8547 <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8]</a> e da Ordem Executiva 14412 <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7]</a>, apontando ativos críticos expostos após 2030 e itens proibidos após 2035.

```mermaid
flowchart LR
    A["1. Repositórios e Infra<br>Código, TLS, JWT e Pacotes"] --> B["2. Agente Somente Leitura<br>Harness Isolado por Evento"]
    B --> C["3. Inventário CBOM<br>OWASP CycloneDX e ECMA-424"]
    C --> D["4. Regras Determinísticas<br>NIST IR 8547 e EO 14412"]
    D --> E{"Aprovação Humana<br>Dono do Serviço"}
    E -->|Autorizado| F["PR Controlado em Produção<br>Rotação e TLS 1.3 RFC 10024"]
    E -->|Bloqueado| G["Fila de Priorização<br>Sem Tocar Produção"]
```

Quando o diagnóstico exige ação no código, como atualizar bibliotecas para ML-KEM ou configurar troca de chaves híbrida em TLS 1.3 via RFC 10024 <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5]</a>, o agente pode no máximo redigir uma proposta de pull request em branch isolada. Nenhuma rotação de chave, alteração de autoridade certificadora ou refatoração criptográfica toca produção sem revisão técnica e aprovação humana explícita, reforçando o princípio de que <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">todo fluxo em produção precisa de um responsável identificado assinando pela entrega</a>.

## Matriz de normas, prazos e papéis

Separar o que é mandato normativo do que é responsabilidade de execução evita que times de engenharia confundam pesquisa de algoritmos com disciplina operacional.

| Elemento da transição | Escopo técnico | Marco ou trava vigente | Papel na arquitetura agêntica |
| :--- | :--- | :--- | :--- |
| Ordem Executiva 14412 | Ativos federais e fornecedores críticos | Chaves até 31 de dez. de 2030 e assinaturas até 31 de dez. de 2031 | Define prioridade de SLA para serviços críticos |
| NIST IR 8547 | RSA, ECDSA, EdDSA, DH e ECDH | Obsoletos após 2030 e proibidos após 2035 | Alimenta regras determinísticas de bloqueio |
| FIPS 203, 204 e 205 | Padrões ML-KEM, ML-DSA e SLH-DSA | Padrões finais em vigor desde agosto de 2024 | Alvo técnico das recomendações de migração |
| NSA PP-26-4956 e CNSA 2.0 | ML-KEM-1024, ML-DSA-87 e TLS 1.3 RFC 10024 | Ação imediata contra coleta para decifragem futura | Guia configuração híbrida em tráfego sensível |
| OWASP CycloneDX CBOM | Inventário ECMA-424 de chaves e algoritmos | Formato legível por máquina na v1.6 ou superior | Contrato de saída obrigatório do agente leitor |
| Agente de auditoria e humano | Leitura de código e revisão de mudanças | Modo somente leitura e aprovação humana obrigatória | Agente mapeia e humano aprova antes de produção |

## Por onde começar sem parar a operação

A corrida para 2030 não exige trocar toda a pilha criptográfica em uma sexta-feira à noite. Ela exige acabar com a cegueira sobre o parque atual antes que contratos corporativos, auditorias de fornecedores e prazos federais travem lançamentos inteiros.

O primeiro passo prático de engenharia é rodar um pipeline isolado de descoberta somente leitura sobre os vinte repositórios mais críticos do negócio, consolidando o arquivo CBOM no mesmo ciclo de CI que já verifica dependências comuns. A partir daí, a liderança técnica enxerga onde moram certificados longos, tokens JWT legados e bibliotecas sem suporte híbrido, priorizando cada alteração sob controle humano.

> **Estruture pipelines auditáveis de engenharia na hsnlabs:** No Agentic Bootcamp™, nossos engenheiros trabalham ao lado do seu time técnico para desenhar fronteiras no <a href="https://hsnlabs.ai/canvas/">The Agentic Canvas™</a>, isolar conectores MCP somente leitura e validar fluxos determinísticos com aprovação humana em 1 a 5 dias. <a href="https://hsnlabs.ai/bootcamp/">Conhecer o Agentic Bootcamp™</a>.

## Referências

1. <a href="https://startups.com.br/ciberseguranca/em-acao-conjunta-big-techs-fazem-apelo-por-criptografia">[1] Leandro Miguel Souza, Startups.com.br: Em ação conjunta, big techs fazem apelo por criptografia pós-quântica</a>
2. <a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">[2] Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI e Oracle: Joint statement on transition to post-quantum cryptography</a>
3. <a href="https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities">[3] White House ONCD, NSA e CISA: Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities</a>
4. <a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation">[4] National Security Agency: NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems</a>
5. <a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">[5] National Security Agency: Immediate Actions to Push Toward Post-Quantum, Cybersecurity Advisory PP-26-4956</a>
6. <a href="https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html">[6] Shikhar Gupta, CNBC: Tech, Microsoft, Anthropic warn on quantum crypto and NSA advisory</a>
7. <a href="https://blog.cloudflare.com/post-quantum-eo-2026">[7] Sharon Goldberg e Vincent Voci, Cloudflare Blog: The White House's post-quantum executive order is an important milestone</a>
8. <a href="https://csrc.nist.gov/pubs/ir/8547/final">[8] National Institute of Standards and Technology: NIST IR 8547 Final, Transition to Post-Quantum Cryptography Standards</a>
9. <a href="https://cyclonedx.org/capabilities/cbom">[9] OWASP Foundation e CycloneDX: Cryptography Bill of Materials Standard, v1.6 e ECMA-424</a>

## Artigos relacionados

- <a href="/blog/pt/post/como-construir-ontologia-enterprise-do-zero/">Como Construir uma Ontologia Enterprise do Zero: Passo a Passo</a>
- <a href="/blog/pt/post/agentes-always-on-arquitetura-orientada-eventos/">Arquitetura Agêntica Always-On: Agentes 24h Sem Desperdício de Tokens</a>
- <a href="/blog/pt/post/o-que-e-agent-harness-producao/">A Anatomia do Agent Harness em 2026</a>
- <a href="/blog/pt/post/isolamento-perimetro-mcp-contratos-dados/">Como Protegemos Bancos de Dados Enterprise de Agentes de IA</a>
- <a href="/blog/pt/post/de-usuario-a-gerente-de-agentes-assinatura-no-cpf/">De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele</a>
