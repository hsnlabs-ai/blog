# Metodologia de TL;DR e Open Graph · hsnlabs

## Arquitetura Validada · 2B + 3A

1. **Open Graph e Twitter (`overrides/base.html`):**
   - `og:title` permanece limpo, sem sufixos artificiais.
   - `og:description` e `twitter:description` usam `TL;DR: {{ page.meta.tldr }}` quando `tldr` existe no frontmatter, com fallback para `page.meta.description`.
   - `<meta name="description">` permanece independente usando `page.meta.description` para busca orgânica no Google e schema `TechArticle`.
2. **Bloco no Artigo (`overrides/modules/content.html` + `docs/stylesheets/extra.css`):**
   - Caixa Paper Wireframe `.article-tldr-box` posicionada logo após o cabeçalho e datas e antes da imagem hero, garantindo leitura em até 3 segundos antes do corpo do artigo.
   - Exibe a mesma frase de `tldr` usada no OG e até 2 bullets curtos em `tldr_points` com prova numérica, arquitetura ou decisão prática.

## Regras de Qualidade e Voz · Zero AI Slop

- **Orçamento rígido de `tldr`:** entre 80 e 140 caracteres em PT e EN, garantindo que `TL;DR: ` + `tldr` caiba inteiro até 147 caracteres no preview mobile de WhatsApp, Slack, Telegram e X.
- **Orçamento de `tldr_points`:** exatamente 2 bullets curtos, cada um com 45 a 125 caracteres, sempre trazendo dado verificável, sistema concreto ou regra de decisão.
- **Fórmula causal do Hugo:** condição errada ou custo oculto + mecanismo concreto + consequência na operação ou DRE.
- **Teste do senso comum:** o leitor precisa identificar em 3 segundos qual tese é defendida contra ou a favor do senso comum para decidir se compartilha.
- **Higiene tipográfica:** apenas vírgulas e pontos finais, zero travessões `—` ou `–`, zero parênteses `(` ou `)` em textos em português, zero emojis.
- **Bloqueios anti-slop:** proibido iniciar com `Veja como`, `Neste artigo`, `Descubra por que`, `Saiba como`, `Entenda como`, `Em um mundo onde`, `In this article`, `Discover how`, `Learn how`; proibido usar `crucial`, `transformador`, `revolucionário`, `robusto`, `holístico`, `paradigma`, `jornada`, `alavancar`, `potencializar`, `game-changer`, `seamless`, `delve`, `tapestry`, `unlock`; proibido paralelismo negativo `Não é apenas X, é Y` ou `It's not just X, it's Y`.
