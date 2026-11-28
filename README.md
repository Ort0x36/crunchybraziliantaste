# Crunchy Brazilian Taste · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - `rasgado()` e `faixa_rasgada()` geram os recortes de papel rasgado (clip-paths das fotos e bordas das seções).
  - Selo em vetor em `assets-src/logo.py`: "Crunchy" em curvas da Kurale engrossada e "Brazilian taste" em curvas da Nunito Sans (`assets-src/fontes-logo/`, OFL), anel duplo, chapéu, traço com fouet e 3 estrelas desenhados como no logo do Instagram.
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. O Google, a sacola e as legendas mostram +353 83 122 8055, que vira `353831228055`; confirmar com a loja.
- Ideias principais:
  - "Monte sua festa": convidados, tipo de festa (regra de bolso ajustável), fritos/assados/os dois; calcula salgados e docinhos, escolhe a combinação de Kits 1/2/3 mais barata que cobre a festa (função `melhor()`), bandeja que enche, kits editáveis, sabores publicados, data e horário só dentro do horário de cada dia, retirada ou "perguntar sobre entrega"; mensagem pronta no WhatsApp (`mensagem()`), no idioma escolhido.
  - "Pão de queijo at home": dados do rótulo (25 un., 180 °C, 15 a 18 min) e forno com timer real de 15 minutos ou demonstração em 15 segundos; pedido de pacotes congelados.
  - Status "open now" com o horário de cada dia da bio (`HORAS`, `Europe/Dublin`) e semana com o dia de hoje marcado.
  - Botão EN/PT: inglês por padrão, português se o navegador estiver em português (`localStorage` lembra a escolha).
- Kits e preços: capas dos destaques "Kit festa" e "Menu" do Instagram (ver `docs/pesquisa.md`). Kits 4 e 5 ficaram de fora (preço não aparece).
- Fotos (`img/`): posts, quadros de reels e capas de destaques do Instagram @crunchybraziliantaste. A foto da equipe (`equipe.jpg`) foi espelhada para desfazer o espelho da câmera do reel. Nenhuma criança, nenhum banco de imagem.
