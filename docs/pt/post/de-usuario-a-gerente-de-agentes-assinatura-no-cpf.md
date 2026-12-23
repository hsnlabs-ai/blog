---
title: "De usuário a gerente de agentes: todo agente vai ter um CPF assinando por ele"
date: "2026-12-04"
category: Future of Work
tags:
  - future-of-work
  - ai-governance
  - cpf
  - gov-br
  - accountability
description: "Como o profissional de escritório passa de usuário de chat a gerente de agentes às 9h, assumindo risco, bônus e assinatura no CPF com infraestrutura Gov.br."
author: Hugo S. Nascimento
image: assets/images/posts/from-ai-user-to-agent-manager-cpf-accountability/cover.webp
canvas_banner: true
tldr: Projetos de IA travam às 9h, não no modelo. Todo agente em produção exige um CPF assinando pelas alçadas e dividindo o ganho gerado.
tldr_points:
- Separe grupos abertos de fluxos determinísticos em ERP com assinatura no CPF via Datavalid, e-CPF ou PAdES no Gov.br.
- Trave a aprovação com validade que expira se modelo ou regra mudar, somando bônus variável para evitar sabotagem.
---

*Tempo de leitura: 7 minutos. Autor: Hugo S. Nascimento.*

<!-- more -->

Desde 2023, colocando agentes em produção na Eva People e na hsnlabs com mais de um milhão de interações reais, vi o mesmo problema travar empresas inteiras. O gargalo raramente está na inteligência do modelo. A trava aparece na manhã seguinte, quando um fluxo erra e ninguém sabe quem responde por aquilo.

Em outubro de 2026, a Microsoft ofereceu saída voluntária para 60 mil funcionários <a href="https://techcrunch.com/2026/11/18/microsoft-ceo-satya-nadella-explains-why-he-asked-60k-employees-to-quit/">[1]</a>. No mês seguinte, no DealBook Summit, Satya Nadella citou os 11 desenvolvedores do Cowork construindo uma fábrica de software e afirmou que todo profissional vai virar gerente de agentes <a href="https://techcrunch.com/2026/11/18/microsoft-ceo-satya-nadella-explains-why-he-asked-60k-employees-to-quit/">[1]</a>. Antes disso, no The Pragmatic Engineer, ele reconheceu que o discurso do setor gerou ansiedade em quem sente perder controle do próprio trabalho <a href="https://finance.yahoo.com/technology/ai/articles/microsoft-ceo-satya-nadella-explains-004256847.html">[2]</a>.

Fora da engenharia, esse cargo ainda parece vago. Gerenciar agentes significa responder pelo resultado que a máquina entrega. Todo agente em produção terá um CPF assinando por ele.

## Fim do usuário isolado

Hoje quase todo escritório usa inteligência artificial como apoio individual para resumir reunião ou revisar e-mail. Isso poupa alguns minutos na mesa de cada analista, mas deixa o processo da empresa intacto e o custo de coordenação igual.

A passagem para <a href="/blog/pt/post/o-fenomeno-high-ic/">o profissional de alto impacto individual</a> acontece quando a empresa para de pagar por cliques em tela e cobra responsabilidade sobre entregas em escala. Como mostrei em <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">o fim do trabalho estável</a>, competir em velocidade com modelos estatísticos é perda de tempo. O valor vai para quem audita e responde pelo resultado final.

## Grupos ou fluxos determinísticos

Na operação diária, o trabalho do gerente se divide em dois formatos bem distintos. Misturar os dois quebra a rotina porque um exige critério editorial e o outro exige travas rígidas sobre ERP, CRM e folha, exatamente onde <a href="/blog/pt/post/fim-licenciamento-por-usuario-saas-2027/">a cobrança por assento no SaaS começa a ruir</a>.

| Dimensão | Grupos de agentes | Fluxos agênticos determinísticos |
| :--- | :--- | :--- |
| Tipo de entrega | Trabalho analítico aberto, dossiês e relatórios | Rotinas ligadas a ERP, CRM, RH e cobrança |
| Papel humano às 9h | Editor-chefe que checa fontes e coerência | Gestor que calibra alçadas e resolve exceções |
| Falha principal | Alucinação plausível ou fonte fraca | Regra comercial violada ou pagamento indevido |
| Trava de governança | Revisão editorial antes de publicar | Limites de valor e bloqueio antes de gravar |
| Padrão de assinatura | Aceite formal da entrega no nome do revisor | Rubrica em etapas críticas e assinatura do fluxo |

Nos grupos de agentes, você é o editor-chefe antes da entrega chegar ao cliente. Nos fluxos determinísticos, base da <a href="/blog/pt/post/matriz-substituicao-bpo/">matriz de substituição de BPO</a>, os robôs já executaram durante a madrugada dentro de regras fechadas e você controla os limites.

## Rotina às 9h

Às nove da manhã, quem gerencia agentes deixa planilhas manuais de lado e abre uma fila dividida em três blocos práticos.

<figure class="article-editorial-figure landscape">
  <img src="../../../assets/diagrams/agent-manager-9am-console-pt.png" alt="Painel operacional do gerente de agentes às 9h mostrando fila de exceções noturnas, revisão editorial de grupos de agentes, calibração de regras e assinatura periódica no CPF" loading="lazy">
  <figcaption class="editorial-caption">Console operacional das 9h: o gerente de agentes limpa exceções noturnas, edita entregas analíticas, calibra alçadas e renova a assinatura periódica no CPF.</figcaption>
</figure>

Primeiro, você resolve as exceções que pararam na madrugada nos fluxos determinísticos, como uma nota divergente ou um desconto acima do teto automático. Depois, revisa as entregas abertas dos grupos de agentes para checar premissas e dados de origem antes da publicação. Por fim, calibra regras e limites para que o desvio de hoje deixe de acontecer amanhã.

## Por que TI trava

Quase toda diretoria tenta empurrar a governança de IA inteira para o diretor de tecnologia. Isso aguenta a fase de piloto e trava assim que os fluxos tocam dinheiro e cliente.

A engenharia domina arquitetura de modelos, telemetria e suítes automatizadas de teste. Só que nenhum time de TI conhece todas as regras tributárias, cláusulas comerciais, exceções trabalhistas ou nuances de cobrança de uma operação inteira. Já vi agente passar em cem por cento dos testes do repositório e errar feio na ponta por ignorar uma regra comercial que só o dono do processo dominava.

A governança precisa ser descentralizada. A tecnologia mantém a infraestrutura e a observabilidade central, enquanto o dono de cada processo assina pelos fluxos da própria área, como detalhamos no <a href="/blog/pt/post/playbook-c-suite-protecao-margem/">playbook C-suite de proteção de margem</a>.

## Assinar o fluxo vivo

Assinar um fluxo em produção difere totalmente de assinar um PDF parado no fim de um processo antigo. Modelos atualizam, prompts mudam e APIs ganham novos parâmetros toda semana. Um documento morto aprovado meses atrás não garante nada hoje.

O desenho que funciona em operações críticas leva a clareza de plataformas como DocuSign e ClickSign para o fluxo vivo. O gestor lê as etapas críticas em linguagem simples, sem código, audita amostras recentes, ajusta limites e rubrica os pontos sensíveis. No fechamento, assina no próprio CPF com validade temporal, como 30 ou 90 dias, e revogação automática se prompt, modelo ou regra mudar em produção. Conselhos já cobram esse lastro em <a href="/blog/pt/post/agentes-profissoes-reguladas-oab-cfm-crea-lastro-cpf/">profissões reguladas como advocacia, medicina e engenharia</a>.

## Infraestrutura brasileira no CPF

Agentes operam em milissegundos, mas nunca terão CPF, patrimônio ou responsabilidade civil em tribunal. Quanto mais barato fica gerar texto e rodar automação, mais caro vale o aval verificável de um humano identificado.

O Brasil sai na frente por já operar uma rede nacional ligada ao CPF. O Gov.br somava 175 milhões de usuários e cerca de 1,1 milhão de assinaturas diárias em março de 2026 <a href="https://agenciabrasil.ebc.com.br/radioagencia-nacional/geral/audio/2026-03/govbr-atinge-175-mi-de-usuarios-com-mais-de-4-mil-servicos-federais">[3]</a>, chegando a aproximadamente 179,5 milhões de contas em outubro segundo dados do Ministério da Gestão em auditoria do TCU, mesmo com 84,6 milhões de cidadãos sem uso em 2025 <a href="https://www.uol.com.br/tilt/noticias/redacao/2026/11/11/govbr-84-milhoes-ficaram-fora-em-2025-e-servicos-falham-no-presencial.ghtm">[4]</a>. As contas dividem confiança em Bronze pela Receita ou INSS, Prata via biometria da CNH ou bancos e Ouro via Justiça Eleitoral, Carteira de Identidade Nacional ou certificado ICP-Brasil <a href="https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br">[5]</a>.

O amparo legal vem da Lei nº 14.063 de 2020 no Art. 4º <a href="https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14063.htm">[6]</a> e da Medida Provisória nº 2.200-2 de 2001 que criou a ICP-Brasil <a href="https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm">[7]</a>. Porém, o Decreto nº 8.936 de dezembro de 2016 <a href="https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8936.htm">[8]</a> e a Portaria SGD/MGI nº 7.076 de 2024 <a href="https://www.gov.br/governodigital/pt-br/identidade/assinatura-eletronica/assinatura-eletronica-para-orgaos">[9]</a> <a href="https://manual-integracao-assinatura-eletronica.readthedocs.io/en/latest/iniciarintegracao.html">[10]</a> travam as APIs diretas do Login Único e da Assinatura Avançada exclusivamente em domínios oficiais de governo.

```mermaid
flowchart LR
    A["1. Snapshot do Fluxo<br>Grafo, Regras e SHA-256"] --> B{"Plataforma Privada<br>ou Domínio Público"}
    B -->|Via A Comercial| C["SERPRO Datavalid e e-CPF<br>Biometria 99,9% e MP 2.200-2"]
    B -->|Via B Externa| D["Portal Gov.br Prata ou Ouro<br>Assinatura PAdES do ITI"]
    C --> E["4 Checagens Criptográficas<br>Cadeia, CPF, Hash e ID"]
    D --> E
    E --> F["Selo Efêmero Ativo<br>Expira por Prazo ou Drift"]
```

Por essa regra, plataformas privadas operam duas vias. Na Via A interna, validam o CPF pelo SERPRO Datavalid, que atinge 99,9% de acurácia biométrica em quase 2 bilhões de consultas <a href="https://www.serpro.gov.br/menu/noticias/noticias-2025/datavalid-foto-referencia">[12]</a>, junto a certificados e-CPF ICP-Brasil. Na Via B externa, exportam um PDF imutável de auditoria para assinatura gratuita com certificado avançado emitido no Portal Gov.br via ITI <a href="https://www.gov.br/iti/pt-br/assuntos/assinatura-eletronica-avancada">[11]</a> e conferem o retorno no verificador público VALIDAR <a href="https://www.gov.br/iti/pt-br/termo-de-uso-e-politica-de-privacidade-validar">[13]</a>.

Essa prova virou requisito de seguro desde janeiro de 2026, quando os endossos ISO da Verisk liderados pelo CG 40 47 excluíram danos de IA generativa das apólices gerais <a href="https://www.independentagent.com/vu_resource/verisk-to-roll-out-new-general-liability-exclusions-for-generative-ai-exposures/">[14]</a> <a href="https://aicoverageguide.com/cg-40-47.html">[15]</a>. O espaço foi ocupado por seguradoras especializadas como a Testudo <a href="https://aicoverageguide.com/cg-40-47.html">[15]</a> e a estrutura Vanguard AI da Chaucer com a Armilla AI <a href="https://www.armilla.ai/resources/chaucer-and-armilla-launch-vanguard-ai-to-clarify-cyber-technology-and-ai-liability-in-a-single-coordinated-structure">[16]</a>, que exigem relatórios contínuos e dono identificado para subscrever risco.

## Ônus e bônus juntos

Falta encarar a parte desconfortável da conta. Quem coloca o próprio CPF na reta assinando por agentes em produção não pode carregar todo o risco jurídico enquanto a empresa embolsa toda a escala sozinha.

Levantamento da WRITER de abril de 2026 com 2.400 profissionais mostrou que 29% dos funcionários e 44% da Geração Z admitem sabotar a estratégia de IA da empresa, e 54% da alta liderança vê a organização dividida pelo tema <a href="https://www.writer.com/blog/enterprise-ai-adoption-2026">[17]</a>. Em outubro de 2026, Joshua Gans e Peter Landry provaram no estudo 35950 do NBER que trabalhadores em salário fixo obstruem sistemas que ameaçam seu posto, enquanto bônus críveis ou participação no ganho removem o bloqueio <a href="https://www.nber.org/system/files/working_papers/w35950/w35950.pdf">[18]</a>.

Desenvolvedores recebem para fechar tickets. O gerente de agentes é sócio operacional do fluxo e precisa ganhar comissão ou bônus sobre o ganho gerado com segurança, seja em vendas ou redução de perdas. Sem esse alinhamento, a empresa fabrica sabotadores silenciosos. No fim, como vimos na construção de <a href="/blog/pt/post/gtm-e-menos-sobre-funil-e-mais-sobre-gravidade-do-mercado/">gravidade de mercado em B2B</a>, confiança sustentada na ponta vale muito mais do que automação sem dono.

## Referências e bibliografia

1. <a href="https://techcrunch.com/2026/11/18/microsoft-ceo-satya-nadella-explains-why-he-asked-60k-employees-to-quit/">[1] Julie Bort, TechCrunch: Microsoft CEO Satya Nadella explains why he asked 60K employees to quit</a>
2. <a href="https://finance.yahoo.com/technology/ai/articles/microsoft-ceo-satya-nadella-explains-004256847.html">[2] Yahoo Finance e The Pragmatic Engineer: Declaração de Satya Nadella sobre ansiedade e perda de controle</a>
3. <a href="https://agenciabrasil.ebc.com.br/radioagencia-nacional/geral/audio/2026-03/govbr-atinge-175-mi-de-usuarios-com-mais-de-4-mil-servicos-federais">[3] Agência Brasil EBC: Gov.br atinge 175 mi de usuários, com mais de 4 mil serviços federais</a>
4. <a href="https://www.uol.com.br/tilt/noticias/redacao/2026/11/11/govbr-84-milhoes-ficaram-fora-em-2025-e-servicos-falham-no-presencial.ghtm">[4] UOL Tilt: Gov.br, 84 milhões não usaram plataforma em 2025 e auditoria do TCU</a>
5. <a href="https://www.serpro.gov.br/menu/noticias/noticias-2025/recorde-usuarios-ouro-gov.br">[5] Serpro: Gov.br e níveis de confiabilidade Bronze, Prata e Ouro</a>
6. <a href="https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14063.htm">[6] Presidência da República: Lei nº 14.063, de 23 de setembro de 2020</a>
7. <a href="https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm">[7] Presidência da República: Medida Provisória nº 2.200-2, de 24 de agosto de 2001</a>
8. <a href="https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8936.htm">[8] Presidência da República: Decreto nº 8.936, de 19 de dezembro de 2016</a>
9. <a href="https://www.gov.br/governodigital/pt-br/identidade/assinatura-eletronica/assinatura-eletronica-para-orgaos">[9] Secretaria de Governo Digital MGI: Assinatura Eletrônica para Órgãos e Portaria 7.076 de 2024</a>
10. <a href="https://manual-integracao-assinatura-eletronica.readthedocs.io/en/latest/iniciarintegracao.html">[10] Secretaria de Governo Digital: Roteiro de Integração API Assinatura Avançada GOV.BR</a>
11. <a href="https://www.gov.br/iti/pt-br/assuntos/assinatura-eletronica-avancada">[11] ITI: Assinatura eletrônica avançada GOV.BR</a>
12. <a href="https://www.serpro.gov.br/menu/noticias/noticias-2025/datavalid-foto-referencia">[12] Serpro: Datavalid, validação biométrica com 99,9% de acurácia</a>
13. <a href="https://www.gov.br/iti/pt-br/termo-de-uso-e-politica-de-privacidade-validar">[13] ITI: Termo de uso e verificação pública VALIDAR</a>
14. <a href="https://www.independentagent.com/vu_resource/verisk-to-roll-out-new-general-liability-exclusions-for-generative-ai-exposures/">[14] Big I Virtual University: Verisk ISO CG 40 47 Generative AI Exclusions</a>
15. <a href="https://aicoverageguide.com/cg-40-47.html">[15] AI Liability Insurance Buyer's Guide: CG 40 47 e seguradora Testudo</a>
16. <a href="https://www.armilla.ai/resources/chaucer-and-armilla-launch-vanguard-ai-to-clarify-cyber-technology-and-ai-liability-in-a-single-coordinated-structure">[16] Armilla AI e Chaucer: Lançamento do programa Vanguard AI</a>
17. <a href="https://www.writer.com/blog/enterprise-ai-adoption-2026">[17] WRITER e Workplace Intelligence: Enterprise AI adoption in 2026</a>
18. <a href="https://www.nber.org/system/files/working_papers/w35950/w35950.pdf">[18] Joshua S. Gans e Peter Landry, NBER Working Paper 35950: Training Your Replacement</a>

## Artigos relacionados

- <a href="/blog/pt/post/matriz-substituicao-bpo/">A Matriz de Substituição de BPO: Métricas Operacionais e Financeiras</a>
- <a href="/blog/pt/post/o-fenomeno-high-ic/">O Fenômeno High IC: Produtividade e Equipes Enxutas</a>
- <a href="/blog/pt/post/agentes-profissoes-reguladas-oab-cfm-crea-lastro-cpf/">Agentes em profissões reguladas: por que OAB, CFM e Crea exigem lastro no CPF</a>
- <a href="/blog/pt/post/fim-do-trabalho-estavel-transicao-fluxos-agenticos/">O fim do trabalho estável: da reação contra a IA aos fluxos agênticos</a>
- <a href="/blog/pt/post/fim-licenciamento-por-usuario-saas-2027/">O fim da cobrança por usuário no SaaS: quando a IA assume a interface em 2027</a>
- <a href="/blog/pt/post/playbook-c-suite-protecao-margem/">Playbook C-Suite: Proteção de Margem e Redução de Custos com Software Agêntico</a>
- <a href="/blog/pt/post/gtm-e-menos-sobre-funil-e-mais-sobre-gravidade-do-mercado/">GTM é menos sobre funil e mais sobre gravidade do mercado</a>
- <a href="https://hsnlabs.ai/bootcamp/">Conhecer o Agentic Bootcamp™ da hsnlabs</a>
