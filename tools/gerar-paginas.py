#!/usr/bin/env python3
"""Gera as páginas de cidade da Speed Turbo a partir de tools/cidades.json.

Uso:  python3 tools/gerar-paginas.py
Saída: index.html, campos-belos.html, sao-domingos.html, bom-jesus-da-lapa.html,
       correntina.html, links.html e sitemap.xml (na raiz do projeto).
"""
import json
import datetime
from html import escape
from pathlib import Path
from urllib.parse import quote

LAZY = ' loading="lazy"'
CURRENT = ' aria-current="page"'
RAIZ = Path(__file__).resolve().parent.parent
BASE = "https://lp.speedturbo.com.br"
V = datetime.date.today().strftime("%Y%m%d")  # cache-busting dos assets

DADOS = json.loads((RAIZ / "tools" / "cidades.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- ícones
def icon(nome, cls="ico"):
    p = {
        "check": '<path d="M20 6 9 17l-5-5"/>',
        "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
        "wifi": '<path d="M5 12.55a11 11 0 0 1 14.08 0"/><path d="M1.42 9a16 16 0 0 1 21.16 0"/><path d="M8.53 16.11a6 6 0 0 1 6.95 0"/><path d="M12 20h.01"/>',
        "gamepad": '<path d="M6 11h4M8 9v4M15 12h.01M18 10h.01"/><rect x="2" y="6" width="20" height="12" rx="6"/>',
        "tv": '<rect x="2" y="7" width="20" height="13" rx="2"/><path d="m17 2-5 5-5-5"/>',
        "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M12 18h.01"/>',
        "monitor": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
        "box": '<rect x="3" y="8" width="18" height="10" rx="2"/><path d="M7 13h.01M11 13h6"/><path d="m9 4 3 3 3-3"/>',
        "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
        "film": '<rect x="2" y="2" width="20" height="20" rx="2.5"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/>',
        "radio": '<circle cx="12" cy="12" r="2"/><path d="M16.24 7.76a6 6 0 0 1 0 8.49M7.76 16.24a6 6 0 0 1 0-8.49M19.07 4.93a10 10 0 0 1 0 14.14M4.93 19.07a10 10 0 0 1 0-14.14"/>',
        "refresh": '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5M3 21v-5h5"/>',
        "cloud": '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9z"/>',
        "gift": '<path d="M20 12v10H4V12M2 7h20v5H2zM12 22V7"/><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
        "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>',
        "receipt": '<path d="M4 2v20l3-2 2 2 3-2 3 2 2-2 3 2V2l-3 2-2-2-3 2-3-2-2 2z"/><path d="M8 8h8M8 12h8M8 16h5"/>',
        "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
        "chev": '<path d="m6 9 6 6 6-6"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "close": '<path d="M18 6 6 18M6 6l12 12"/>',
        "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="m9 16 2 2 4-4"/>',
        "play": '<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4z"/>',
    }[nome]
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>')

WA_SVG = ('<svg class="ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.44-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.21-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.22 3.07c.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.07-.12-.27-.2-.57-.35z"/>'
          '<path d="M12.05 21.78h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.98 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.43 9.88-9.88 9.88zm8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.9c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.69 1.45h.01c6.55 0 11.89-5.34 11.89-11.9 0-3.18-1.24-6.17-3.49-8.42z"/></svg>')

STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 17.27 18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>'

# ---------------------------------------------------------------- conteúdo fixo
CANAIS = [  # arquivo, nome (logos oficiais do portal Watch)
    ("hbo", "HBO Max"), ("telecine", "Telecine"), ("premiere", "Premiere"), ("espn", "ESPN"),
    ("tvglobo", "TV Globo"), ("sportv", "SporTV"), ("universal", "Universal+"), ("sony1", "Sony One"),
    ("warner", "Warner"), ("tnt", "TNT"), ("discovery", "Discovery"), ("cnn", "CNN Brasil"),
    ("globonews", "GloboNews"), ("multishow", "Multishow"), ("megapix", "Megapix"), ("gloob", "Gloob"),
    ("amc", "AMC"), ("gpnovelas", "Globoplay Novelas"),
]
DESTAQUES = [  # arquivo, título, selo
    ("the-last-of-us", "The Last of Us", "Séries"), ("premier-league", "Premier League", "Esportes"),
    ("hellboy", "Hellboy e o Homem Torto", "Filmes"), ("por-amor", "Por Amor", "Novelas"),
    ("rick-and-morty", "Rick and Morty", "Animação"), ("nba", "NBA", "Esportes"),
    ("supergirl", "Supergirl", "Filmes"), ("for-life", "For Life", "Séries"),
    ("kill", "Kill: O Massacre no Trem", "Filmes"), ("masterchef", "MasterChef", "Realities"),
    ("sudamericana", "Conmebol Sudamericana", "Esportes"), ("idade-dourada", "A Idade Dourada", "Séries"),
    ("meu-nome-e-gal", "Meu Nome é Gal", "Filmes"), ("nfl", "NFL", "Esportes"),
    ("the-tudors", "The Tudors", "Séries"), ("premonicao-6", "Premonição 6", "Filmes"),
]
HERO_POSTERS = ["the-last-of-us", "premier-league", "hellboy", "por-amor", "rick-and-morty", "nba",
                "supergirl", "masterchef", "sudamericana", "idade-dourada", "kill", "for-life"]
REVIEWS = [
    ("S", "#5c6bc0", "Sérgio Lemes", "Bons serviços de fornecimento de internet! Bom atendimento e rapidez no atendimento de solicitações!"),
    ("A", "#8d6e63", "Ana Rita Rodrigues de Lucena", "É a melhor internet de Posse, não tem outra melhor. E quem fala mal contrata outra e se arrepende."),
    ("P", "#607d8b", "Paulo Henrique", "Uma ótima entrega de internet e um atendimento top. Recomendo muito!"),
    ("A", "#03a9f4", "Ana Paula Oliveira Rocha", "Atendimento excelente, a melhor internet da região 😀"),
]
POR_QUE = [
    ("zap", "100% fibra óptica", "Fibra de ponta a ponta até a sua casa: estável mesmo em dia de chuva."),
    ("gift", "Instalação grátis", "No plano fidelidade, a instalação e o equipamento em comodato saem por nossa conta."),
    ("gamepad", "Feita para jogar", "Ping baixo e conexão estável para jogar online sem lag."),
    ("tv", "TV e streaming inclusos", "A Watch TV vem no plano: canais ao vivo, filmes, séries e esportes."),
    ("receipt", "Uma fatura só", "Internet e streaming juntos, sem pagar várias assinaturas separadas."),
    ("headset", "Suporte aqui da região", "Atendimento de verdade, de quem conhece a sua cidade."),
]

def faq_itens(c):
    itens = [
        ("A instalação é realmente grátis?",
         "Sim! No plano fidelidade, isentamos 100% da taxa de instalação e o equipamento fica em comodato."),
    ]
    if c["tem_watch"]:
        itens += [
            ("O que é a Watch TV?",
             "É a plataforma de streaming que vem junto com o seu plano Speed Turbo. São filmes, séries, esportes, "
             "conteúdo infantil e canais ao vivo em um só app, com HBO Max, Telecine, Premiere, ESPN e muito mais."),
            ("Como eu acesso a Watch TV?",
             "Depois da instalação você recebe um e-mail de boas-vindas da Watch. É só clicar em “Ativar conta” "
             "(o link vale por 24 horas), criar o seu perfil e senha e pronto. Também dá para ativar por SMS em "
             "play.watch.tv.br/ative. Nas lojas de aplicativo, procure por “Watch Brasil”."),
            ("Em quais aparelhos dá para assistir?",
             "Smart TVs a partir de 2022 (Samsung, LG, Android TV, Roku e Vidaa), celular e tablet Android ou iPhone, "
             "computador pelo navegador e TV Box ou sticks como Fire Stick, Mi TV Stick e Roku Express."),
            ("Posso assistir em mais de uma tela?",
             "Sim! São até 8 perfis e até 4 telas ao mesmo tempo. Nos canais ao vivo, o limite é de 3 telas simultâneas."),
            ("Tem conteúdo infantil?",
             "Tem sim. O app tem perfil Kids e controle parental, para as crianças assistirem com segurança."),
        ]
    itens += [
        ("Tenho fidelidade com outra operadora, e agora?",
         "Chame nossa equipe no WhatsApp. Temos condições especiais para ajudar na sua migração sem dor de cabeça."),
        ("A internet funciona bem em dias de chuva?",
         "Sim! Nossa rede é 100% fibra óptica de ponta a ponta, muito mais estável que rádio ou cabo de cobre, mesmo com chuva."),
    ]
    return itens


# ---------------------------------------------------------------- helpers
def url_cidade(c):
    return f"{BASE}/{c['slug']}" if c["slug"] else f"{BASE}/"

def href_cidade(c):
    return f"/{c['slug']}" if c["slug"] else "/"

def preco_num(p):
    return p.replace(".", "").replace(",", ".")

def wa_link(c, texto):
    return f"https://wa.me/{c['wa']}?text={quote(texto)}"

def nome_plano(p):
    return f"{p['mega']} {p['unidade'].capitalize()}"


def card_plano(p, c):
    nome = nome_plano(p)
    cls = "plan" + (" plan--featured" if p.get("destaque") else "")
    badge = f'<span class="plan__badge">{escape(p["badge"])}</span>' if p.get("badge") else ""
    de = (f'<span class="plan__old">de R$ {p["preco_de"]}</span>' if p.get("preco_de")
          else '<span class="plan__old plan__old--empty" aria-hidden="true">&nbsp;</span>')
    reais, cent = p["preco"].split(",")
    bens = "".join(f"<li>{icon('check')}{escape(b)}</li>" for b in p["beneficios"])
    if p.get("watch"):
        logos = "".join(
            f'<img src="assets/img/canais/{a}.webp?v={V}" alt="{n}" loading="lazy" height="18">'
            for a, n in [("hbo", "HBO Max"), ("telecine", "Telecine"), ("premiere", "Premiere"), ("espn", "ESPN")])
        watch = (f'<div class="plan__watch"><div class="plan__watch-top">'
                 f'<img src="assets/img/watch-logo-branco.webp?v={V}" alt="Watch TV" width="84" height="14" loading="lazy">'
                 f'<span>inclusa</span></div>'
                 f'<p>Canais ao vivo, filmes, séries e esportes</p>'
                 f'<div class="plan__logos">{logos}<span>+ muito mais</span></div></div>')
    else:
        watch = '<div class="plan__watch plan__watch--off"><p>Plano só internet, sem a Watch TV</p></div>'
    return f'''
        <article class="{cls}">
          {badge}
          <h3 class="plan__speed"><span class="plan__num">{p["mega"]}</span><span class="plan__unit">{p["unidade"]}</span></h3>
          <p class="plan__desc">{escape(p["desc"])}</p>
          <div class="plan__price">{de}<span class="plan__cur">R$</span><span class="plan__val">{reais}</span><span class="plan__cents">,{cent}<small>/mês</small></span></div>
          {watch}
          <ul class="plan__list">{bens}</ul>
          <button class="btn btn--wa btn--block" type="button" data-plan="{escape(nome)}">{WA_SVG}Assinar o {escape(nome)}</button>
        </article>'''


def jsonld(c, planos, faqs):
    org = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "Speed Turbo Telecom",
        "description": f"Provedor de internet fibra óptica em {c['nome']}"
                       + (", com a Watch TV inclusa no plano: canais ao vivo, filmes, séries e esportes." if c["tem_watch"] else "."),
        "url": url_cidade(c),
        "image": f"{BASE}/assets/img/speed-logo.webp",
        "telephone": "+" + c["wa"],
        "priceRange": "$$",
        "areaServed": [{"@type": "City", "name": a} for a in c["area"]],
        "makesOffer": [{
            "@type": "Offer",
            "name": f"Fibra {nome_plano(p)}" + (" + Watch TV" if p.get("watch") else ""),
            "price": preco_num(p["preco"]), "priceCurrency": "BRL",
        } for p in planos],
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
    }
    dump = lambda d: json.dumps(d, ensure_ascii=False, indent=2)
    return (f'<script type="application/ld+json">\n{dump(org)}\n</script>\n'
            f'  <script type="application/ld+json">\n{dump(faq)}\n</script>')


def head(title, desc, canonical, extra=""):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <script>document.documentElement.classList.add('js')</script>
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Speed Turbo Telecom">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE}/assets/img/og-speed-turbo.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#060b1a">
  <link rel="icon" type="image/png" href="assets/img/favicon.png?v={V}">
  <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png?v={V}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/style.css?v={V}">
  {extra}
</head>'''


def pagina(c, cidades):
    planos = DADOS[c["planos"]] if isinstance(c["planos"], str) else c["planos"]
    c["tem_watch"] = any(p.get("watch") for p in planos)
    menor = min(planos, key=lambda p: float(preco_num(p["preco"])))
    menor_watch = min((p for p in planos if p.get("watch")), key=lambda p: float(preco_num(p["preco"])), default=None)
    faqs = faq_itens(c)

    if c["tem_watch"]:
        title = f"Internet Fibra + Watch TV em {c['nome']} | Speed Turbo"
        desc = (f"Internet fibra óptica em {c['nome']} com a Watch TV inclusa: canais ao vivo, HBO Max, Telecine, "
                f"Premiere e ESPN. Instalação grátis. Planos a partir de R$ {menor['preco']}/mês.")
    else:
        title = f"Internet Fibra Óptica em {c['nome']} | Speed Turbo"
        desc = f"Internet fibra óptica em {c['nome']} com instalação grátis. Planos a partir de R$ {menor['preco']}/mês."

    msg_padrao = f"Olá! Quero saber mais sobre os planos de internet da Speed Turbo em {c['nome']}."
    wa_padrao = wa_link(c, msg_padrao)

    # ---- hero
    poster_cols = []
    for i in range(3):
        sel = HERO_POSTERS[i::3]
        imgs = "".join(f'<img src="assets/img/destaques/{a}.webp?v={V}" alt="" width="360" height="540"{LAZY if i == 2 else ""}>' for a in sel + sel)
        poster_cols.append(f'<div class="wall__col wall__col--{i+1}">{imgs}</div>')
    wall = f'<div class="wall" aria-hidden="true">{"".join(poster_cols)}</div>'

    if c["tem_watch"]:
        hero_chip = f'<span class="chip chip--new"><b>Novidade</b> Watch TV inclusa no plano</span>'
        hero_h1 = 'Internet fibra + TV e streaming <span class="grad">no mesmo plano</span>'
        hero_sub = ("Fibra óptica de ponta a ponta com a <strong>Watch TV</strong>: canais ao vivo, HBO Max, Telecine, "
                    "Premiere, ESPN e muito mais. Tudo numa fatura só, com instalação grátis.")
        teaser_p = menor_watch or menor
        teaser = (f'<p class="hero__price">Internet + Watch TV a partir de <strong class="nw">R$ {teaser_p["preco"]}</strong><span class="nw">/mês</span></p>')
        hero_visual = f'''
      <div class="hero__visual" data-reveal>
        <img class="hero__tv" src="assets/img/mockup-tv.webp?v={V}" alt="App Watch TV aberto numa Smart TV" width="1100" height="573" fetchpriority="high">
        <img class="hero__phone" src="assets/img/mockup-celular.webp?v={V}" alt="App Watch TV no celular" width="374" height="774">
        <div class="hero__float hero__float--a">{icon("radio")}<span><b>Canais</b> ao vivo</span></div>
        <div class="hero__float hero__float--b">{icon("users")}<span><b>4 telas</b> ao mesmo tempo</span></div>
      </div>'''
    else:
        hero_chip = '<span class="chip chip--new"><b>Fibra</b> de ponta a ponta</span>'
        hero_h1 = 'A internet fibra <span class="grad">mais estável da região</span>'
        hero_sub = "Conexão ultraveloz para jogar sem lag, trabalhar sem cair e assistir sem travar. Instalação grátis e suporte aqui da região."
        teaser = f'<p class="hero__price">Planos a partir de <strong class="nw">R$ {menor["preco"]}</strong><span class="nw">/mês</span></p>'
        hero_visual = ""

    canais_strip = "".join(
        f'<li><img src="assets/img/canais/{a}.webp?v={V}" alt="{n}" loading="lazy" height="28"></li>' for a, n in CANAIS)

    cards = "".join(card_plano(p, c) for p in planos)
    dots = "".join(f'<button type="button" aria-label="Ver plano {nome_plano(p)}"></button>' for p in planos)

    # ---- seção Watch
    watch_sec = ""
    if c["tem_watch"]:
        feats = [
            ("film", "+30 mil horas de conteúdo", "Mais de 20 mil títulos: séries, filmes, realities, esportes, notícias e desenhos."),
            ("radio", "Canais ao vivo", "Programação ao vivo de TV aberta, esportes, notícias e infantil, numa plataforma só."),
            ("users", "8 perfis e 4 telas", "Cada um com o seu perfil e até 4 aparelhos assistindo ao mesmo tempo.*"),
            ("shield", "Perfil Kids", "Perfil exclusivo para crianças e controle parental para assistir com segurança."),
            ("refresh", "Novidades toda semana", "Catálogo atualizado toda semana com lançamentos dos estúdios parceiros."),
            ("cloud", "Leve e na nuvem", "Conteúdo 100% em nuvem, sem instalar nada e com baixo consumo de internet."),
        ]
        feat_html = "".join(
            f'<li class="feat" data-reveal><span class="feat__ico">{icon(i)}</span><h3>{t}</h3><p>{d}</p></li>' for i, t, d in feats)
        posters = "".join(
            f'<li class="poster"><img src="assets/img/destaques/{a}.webp?v={V}" alt="{escape(t)}" width="360" height="540" loading="lazy"><span>{s}</span></li>'
            for a, t, s in DESTAQUES)
        devices = [("tv", "Smart TV", "2022 em diante"), ("phone", "Celular e tablet", "Android e iPhone"),
                   ("monitor", "Computador", "direto no navegador"), ("box", "TV Box e sticks", "Fire Stick, Mi Stick, Roku")]
        dev_html = "".join(f'<li>{icon(i)}<span><b>{t}</b>{s}</span></li>' for i, t, s in devices)
        watch_sec = f'''
  <section class="section watch" id="watch-tv" aria-labelledby="watch-title">
    <div class="container">
      <div class="watch__head" data-reveal>
        <img class="watch__logo" src="assets/img/watch-logo-laranja.webp?v={V}" alt="Watch TV" width="240" height="41" loading="lazy">
        <h2 id="watch-title" class="h2">Tudo o que você ama, <span class="grad">a um play de distância</span></h2>
        <p class="lead">A Watch TV é muito mais que um app de filmes: são filmes, séries, esportes, conteúdo infantil e canais ao vivo num lugar só. E ela já vem no seu plano Speed Turbo.</p>
      </div>
      <div class="watch__grid">
        <figure class="watch__shot" data-reveal>
          <img src="assets/img/mockup-aovivo.webp?v={V}" alt="Programação ao vivo no app Watch TV" width="1100" height="951" loading="lazy">
        </figure>
        <ul class="feats">{feat_html}</ul>
      </div>
      <p class="note">*Nos canais ao vivo, até 3 telas simultâneas. Canais e conteúdos variam conforme o plano.</p>
    </div>
    <div class="rail" data-reveal>
      <div class="container rail__head">
        <h3 class="h3">Filmes, séries, novelas e esportes</h3>
        <div class="rail__nav">
          <button type="button" class="icon-btn" data-rail="-1" aria-label="Voltar">{icon("arrow", "ico ico--flip")}</button>
          <button type="button" class="icon-btn" data-rail="1" aria-label="Avançar">{icon("arrow")}</button>
        </div>
      </div>
      <ul class="rail__track" tabindex="0" aria-label="Destaques do catálogo da Watch TV">{posters}</ul>
    </div>
    <div class="container">
      <div class="devices" data-reveal>
        <h3 class="h3">Assista onde quiser</h3>
        <ul>{dev_html}</ul>
      </div>
    </div>
  </section>'''

    why_html = "".join(
        f'<li class="why__item" data-reveal><span class="why__ico">{icon(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>'
        for i, t, d in POR_QUE if (i != "tv" and i != "receipt") or c["tem_watch"])

    passos = [("pin", "Escolha o plano", "Escolha a velocidade ideal e chame a gente no WhatsApp."),
              ("calendar", "Instalação grátis", "Agendamos a instalação no melhor horário para você.")]
    if c["tem_watch"]:
        passos.append(("play", "Ative a Watch TV", "Você recebe o acesso por e-mail e já pode dar o play."))
    else:
        passos.append(("wifi", "Navegue à vontade", "Conexão estável para toda a casa, com suporte aqui da região."))
    passos_html = "".join(
        f'<li class="step" data-reveal><span class="step__n">{n+1}</span>{icon(i)}<h3>{t}</h3><p>{d}</p></li>'
        for n, (i, t, d) in enumerate(passos))

    rev = "".join(
        f'''<figure class="review"><div class="review__head"><span class="review__av" style="background:{cor}">{ini}</span><figcaption>{escape(nome)}<small>Avaliação no Google</small></figcaption><img src="assets/img/google-g.svg" alt="Google" width="20" height="20" loading="lazy"></div><div class="review__stars" aria-label="5 estrelas">{STAR*5}</div><blockquote>“{escape(txt)}”</blockquote></figure>'''
        for ini, cor, nome, txt in REVIEWS)

    faq_html = "".join(
        f'<details class="faq__item"><summary>{escape(q)}{icon("chev")}</summary><p>{escape(a)}</p></details>'
        for q, a in faqs)

    cidades_menu = "".join(
        f'<li><a href="{href_cidade(o)}"{CURRENT if o is c else ""}>{icon("pin")}{escape(o["nome"])}<small>{o["uf"]}</small></a></li>'
        for o in cidades)
    cidades_footer = "".join(f'<li><a href="{href_cidade(o)}">{escape(o["nome"])}</a></li>' for o in cidades)

    nav_watch = '<a href="#watch-tv">Watch TV</a>' if c["tem_watch"] else ""
    watch_foot = (f'<img class="footer__watch" src="assets/img/streaming-by-watch.webp?v={V}" alt="Streaming by Watch" width="240" height="16" loading="lazy">'
                  if c["tem_watch"] else "")
    legal_watch = " Conteúdos e canais da Watch TV variam conforme o plano e podem mudar sem aviso prévio." if c["tem_watch"] else ""

    return f'''{head(title, desc, url_cidade(c), jsonld(c, planos, faqs))}
<body data-wa="{c['wa']}" data-webhook="{DADOS['webhook']}" data-cidade="{escape(c['nome'])}">
  <a class="skip" href="#planos">Pular para os planos</a>

  <header class="header" id="topo">
    <div class="container header__in">
      <a class="header__logo" href="{href_cidade(c)}" aria-label="Speed Turbo Telecom, início"><img src="assets/img/speed-logo.webp?v={V}" alt="Speed Turbo Telecom" width="150" height="44"></a>
      <button class="city-btn" type="button" data-open="cidades" aria-haspopup="dialog">{icon("pin")}<span>{escape(c["curto"])}</span>{icon("chev")}</button>
      <nav class="header__nav" aria-label="Seções">
        <a href="#planos">Planos</a>{nav_watch}<a href="#duvidas">Dúvidas</a>
      </nav>
      <a class="btn btn--wa btn--sm header__cta" href="{wa_padrao}" target="_blank" rel="noopener">{WA_SVG}<span>{c["fone"]}</span></a>
    </div>
  </header>

  <main>
  <section class="hero{" hero--watch" if c["tem_watch"] else ""}">
    {wall}
    <div class="container hero__in">
      <div class="hero__copy" data-reveal>
        <p class="hero__city">{icon("pin")}Speed Turbo em {escape(c["nome"])}</p>
        {hero_chip}
        <h1>{hero_h1}</h1>
        <p class="hero__sub">{hero_sub}</p>
        {teaser}
        <div class="hero__ctas">
          <a class="btn btn--primary btn--lg" href="#planos">Ver planos{icon("arrow")}</a>
          <a class="btn btn--ghost btn--lg" href="{wa_padrao}" target="_blank" rel="noopener">{WA_SVG}Falar no WhatsApp</a>
        </div>
        <ul class="hero__trust">
          <li>{icon("check")}Instalação grátis</li>
          <li>{icon("check")}100% fibra óptica</li>
          <li>{icon("check")}Suporte aqui da região</li>
        </ul>
      </div>{hero_visual}
    </div>
  </section>

  <section class="channels" aria-label="Canais e estúdios da Watch TV"{"" if c["tem_watch"] else " hidden"}>
    <ul class="channels__track">{canais_strip}{canais_strip.replace('alt="', 'aria-hidden="true" alt="')}</ul>
  </section>

  <section class="section plans" id="planos" aria-labelledby="planos-title">
    <div class="container">
      <div class="section__head" data-reveal>
        <span class="kicker">Planos em {escape(c["nome"])}</span>
        <h2 id="planos-title" class="h2">Escolha a sua velocidade</h2>
        <p class="lead">Fibra óptica de verdade, do jeito que a sua casa precisa.{" E com a Watch TV inclusa." if c["tem_watch"] else ""}</p>
      </div>
    </div>
    <div class="plans__scroller" data-reveal>
      <div class="plans__grid plans__grid--{len(planos)}" id="plans-grid">{cards}
      </div>
    </div>
    <div class="plans__dots" role="group" aria-label="Navegar pelos planos">{dots}</div>
    <p class="note container">Valores mensais para {escape(c["nome"])}. Instalação grátis no plano fidelidade.{legal_watch}</p>
  </section>
{watch_sec}
  <section class="section why" aria-labelledby="why-title">
    <div class="container">
      <div class="section__head" data-reveal>
        <span class="kicker">Por que a Speed Turbo</span>
        <h2 id="why-title" class="h2">Internet boa de verdade, <span class="grad">com quem é daqui</span></h2>
      </div>
      <ul class="why__grid">{why_html}</ul>
    </div>
  </section>

  <section class="section steps" aria-labelledby="steps-title">
    <div class="container">
      <div class="section__head" data-reveal>
        <span class="kicker">Simples assim</span>
        <h2 id="steps-title" class="h2">Contratar leva poucos minutos</h2>
      </div>
      <ol class="steps__list">{passos_html}</ol>
    </div>
  </section>

  <section class="section reviews" aria-labelledby="rev-title">
    <div class="container">
      <div class="section__head" data-reveal>
        <span class="kicker">Avaliações no Google</span>
        <h2 id="rev-title" class="h2">Quem é cliente recomenda</h2>
      </div>
    </div>
    <div class="reviews__mask"><div class="reviews__track">{rev}<div class="reviews__dup" aria-hidden="true">{rev}</div></div></div>
  </section>

  <section class="section faq" id="duvidas" aria-labelledby="faq-title">
    <div class="container faq__in">
      <div class="section__head" data-reveal>
        <span class="kicker">Dúvidas</span>
        <h2 id="faq-title" class="h2">Perguntas frequentes</h2>
        <p class="lead">Não achou o que procurava? <a href="{wa_padrao}" target="_blank" rel="noopener">Fale com a gente no WhatsApp</a>.</p>
      </div>
      <div class="faq__list" data-reveal>{faq_html}</div>
    </div>
  </section>

  <section class="cta-final">
    <div class="container cta-final__in" data-reveal>
      <h2 class="h2">Pronto para turbinar a sua casa?</h2>
      <p class="lead">Escolha o seu plano e fale com a nossa equipe de {escape(c["nome"])} agora mesmo.</p>
      <div class="hero__ctas">
        <a class="btn btn--primary btn--lg" href="#planos">Ver planos{icon("arrow")}</a>
        <a class="btn btn--wa btn--lg" href="{wa_padrao}" target="_blank" rel="noopener">{WA_SVG}Chamar no WhatsApp</a>
      </div>
    </div>
  </section>
  </main>

  <footer class="footer">
    <div class="container footer__in">
      <div class="footer__brand">
        <img src="assets/img/speed-logo.webp?v={V}" alt="Speed Turbo Telecom" width="150" height="44" loading="lazy">
        <p>Internet fibra óptica com instalação grátis e suporte aqui da região.</p>
        <p><a href="{wa_padrao}" target="_blank" rel="noopener">{WA_SVG}{c["fone"]}</a></p>
        {watch_foot}
      </div>
      <nav class="footer__cities" aria-label="Cidades atendidas">
        <h2>Cidades atendidas</h2>
        <ul>{cidades_footer}</ul>
      </nav>
    </div>
    <div class="container footer__legal">
      <p>© {datetime.date.today().year} Speed Turbo Telecom. Todos os direitos reservados.</p>
    </div>
  </footer>

  <div class="mbar" aria-label="Ações rápidas">
    <a class="btn btn--primary" href="#planos">Ver planos</a>
    <a class="btn btn--wa" href="{wa_padrao}" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">{WA_SVG}WhatsApp</a>
  </div>

  <dialog class="sheet" id="cidades" aria-labelledby="cidades-title">
    <div class="sheet__head"><h2 id="cidades-title">Escolha a sua cidade</h2><button type="button" class="icon-btn" data-close aria-label="Fechar">{icon("close")}</button></div>
    <ul class="sheet__list">{cidades_menu}</ul>
  </dialog>

  <dialog class="sheet leadbox" id="wa-modal" aria-labelledby="lead-title">
    <div class="sheet__head">
      <div class="lead__who"><img src="assets/img/atendimento-avatar.jpg" alt="" width="44" height="44"><div><h2 id="lead-title">Atendimento Speed Turbo</h2><p><span class="dot"></span>Online agora</p></div></div>
      <button type="button" class="icon-btn" data-close aria-label="Fechar">{icon("close")}</button>
    </div>
    <div class="lead__bubble">Ótima escolha! Para liberar o seu plano <strong id="wa-plan-name"></strong>, me passa o seu nome e o WhatsApp com DDD.</div>
    <form class="lead__form" id="wa-form" novalidate>
      <label for="wa-name">Nome e sobrenome</label>
      <input type="text" id="wa-name" name="nome" autocomplete="name" placeholder="Ex.: Maria Souza" required>
      <label for="wa-phone">WhatsApp com DDD</label>
      <input type="tel" id="wa-phone" name="telefone" autocomplete="tel-national" inputmode="numeric" placeholder="(00) 00000-0000" maxlength="15" required>
      <p class="lead__err" id="wa-err" role="alert" hidden></p>
      <button type="submit" class="btn btn--wa btn--block btn--lg wa-submit">{WA_SVG}Continuar no WhatsApp</button>
      <p class="lead__safe">{icon("shield")}Seus dados são usados só para o atendimento.</p>
    </form>
    <div class="lead__mark">Desenvolvido por <a href="https://fatemarketing.com.br" target="_blank" rel="noopener"><img src="assets/img/fate-logo.png" alt="FATE Marketing" height="14"></a></div>
  </dialog>

  <script src="assets/js/main.js?v={V}" defer></script>
</body>
</html>
'''


def pagina_links(cidades):
    suporte = "https://wa.me/5508001119700?text=" + quote("Olá, preciso de atendimento!")
    itens = "".join(
        f'<li><a class="lt__btn" href="{href_cidade(c)}">{icon("pin")}<span><b>{escape(c["nome"])}</b><small>{c["uf"]} · ver planos</small></span>{icon("arrow")}</a></li>'
        for c in cidades)
    title = "Speed Turbo | Planos de internet fibra + Watch TV"
    desc = "Escolha a sua cidade e conheça os planos de internet fibra da Speed Turbo com a Watch TV inclusa, ou fale com o suporte pelo WhatsApp."
    return f'''{head(title, desc, BASE + "/links")}
<body class="lt-body">
  <main class="lt">
    <div class="wall wall--lt" aria-hidden="true">{"".join(f'<div class="wall__col wall__col--{i+1}">' + "".join(f'<img src="assets/img/destaques/{a}.webp?v={V}" alt="" width="360" height="540">' for a in HERO_POSTERS[i::3]*2) + '</div>' for i in range(3))}</div>
    <div class="lt__card">
      <img class="lt__logo" src="assets/img/speed-logo.webp?v={V}" alt="Speed Turbo Telecom" width="190" height="56">
      <span class="chip chip--new"><b>Novidade</b> Watch TV inclusa no plano</span>
      <h1>Internet fibra + TV e streaming</h1>
      <p>Escolha a sua cidade:</p>
      <ul class="lt__list">{itens}
        <li><a class="lt__btn lt__btn--wa" href="{suporte}" target="_blank" rel="noopener">{WA_SVG}<span>Já sou cliente<small>Suporte pelo WhatsApp</small></span>{icon("arrow")}</a></li>
      </ul>
      <img class="lt__watch" src="assets/img/streaming-by-watch.webp?v={V}" alt="Streaming by Watch" width="200" height="13">
      <p class="lt__foot">© {datetime.date.today().year} Speed Turbo Telecom</p>
    </div>
  </main>
</body>
</html>
'''


def sitemap(cidades):
    hoje = datetime.date.today().isoformat()
    urls = [(url_cidade(c), "1.0" if not c["slug"] else "0.9") for c in cidades] + [(BASE + "/links", "0.5")]
    corpo = "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{hoje}</lastmod>\n    <priority>{p}</priority>\n  </url>\n" for u, p in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{corpo}</urlset>\n'


if __name__ == "__main__":
    cidades = DADOS["cidades"]
    for c in cidades:
        (RAIZ / c["arquivo"]).write_text(pagina(c, cidades), encoding="utf-8")
        print("gerado", c["arquivo"])
    (RAIZ / "links.html").write_text(pagina_links(cidades), encoding="utf-8")
    print("gerado links.html")
    (RAIZ / "sitemap.xml").write_text(sitemap(cidades), encoding="utf-8")
    print("gerado sitemap.xml")
