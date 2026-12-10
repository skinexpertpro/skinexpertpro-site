"""Gera as páginas públicas do Dicionário de Ativos e do Blog do site skinexpertpro.com.

Uso: python3 scripts/gerar_paginas.py
Lê scripts/ativos.json (exportado do Supabase: fichas globais + nº de produtos do catálogo)
e scripts/artigos.py (textos do blog). Gera ativos/, blog/, sitemap.xml e robots.txt.
"""
import html, json, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'scripts'))
from artigos import ARTIGOS  # noqa: E402

SITE = 'https://skinexpertpro.com'
APP = 'https://app.skinexpertpro.com'
FORA = {'lauril-sulfato-sodio'}  # ficha antiga, juntada em "Sulfatos (SLS e SLES)"
ATUALIZADO = 'dez/2026'

ativos = [a for a in json.loads((RAIZ / 'scripts/ativos.json').read_text()) if a['id'] not in FORA]
ativos.sort(key=lambda a: a['nome'].lower())
por_id = {a['id']: a for a in ativos}
e = html.escape

LOGO = (RAIZ / 'scripts/logo.svg').read_text()
IG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.5" cy="6.5" r="0.6" fill="currentColor"></circle></svg>'
MAIL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"></rect><path d="M4 7l8 6 8-6"></path></svg>'


def nome_curto(n):
    n = re.split(r' \(| – ', n)[0].strip()
    return n if (len(n) > 1 and n[1].isupper()) else n[0].lower() + n[1:]


def periodo(p):
    return {'Ambos': 'Manhã e noite', 'Manhã': 'Manhã', 'Noite': 'Noite'}.get((p or '').strip(), p or '')


def topo(ativo_menu):
    itens = [('Dicionário de ativos', '/ativos/'), ('Planos', '/#planos'), ('Dúvidas', '/#duvidas'), ('Blog', '/blog/')]
    links = ''.join(f'<a href="{h}" class="pill-link{" ativo" if n == ativo_menu else ""}"{" aria-current=\"page\"" if n == ativo_menu else ""}>{n}</a>' for n, h in itens)
    return f'''<header class="topo"><nav aria-label="Principal" class="nav">
<div class="nav-esq"><a href="/" class="marca" aria-label="Skin Expert Pro — início">{LOGO}<img src="/img/logo-nome-escuro.png" alt="Skin Expert Pro" height="32"></a>
<span class="nav-links">{links}</span></div>
<div class="nav-dir"><a href="{APP}" class="entrar">Entrar</a><a href="/#planos" class="btn">Testar grátis</a></div>
</nav></header>'''


RODAPE = f'''<footer class="rodape"><div class="rodape-in">
<div class="rodape-topo">
<div class="rodape-marca"><div class="rodape-logo">{LOGO}<img src="/img/logo-nome-creme.png" alt="Skin Expert Pro" height="38"></div>
<p>Ciência cosmética e gestão para esteticistas autônomas. Uma solução da família Expert Pro.</p></div>
<div class="rodape-cols">
<div class="col"><span class="col-tit">Produto</span><a href="/#solucoes">Soluções</a><a href="/#diferencial">Diferencial</a><a href="/#planos">Planos</a><a href="/#duvidas">Dúvidas</a><a href="/ativos/">Dicionário de ativos</a><a href="/blog/">Blog</a></div>
<div class="col col-2"><span class="col-tit">Legal</span><a href="/privacidade.html">Política de Privacidade</a><a href="/termos.html">Termos de Uso</a>
<span class="col-tit col-tit-2">Contato</span><a href="mailto:contato@skinexpertpro.com" class="ico">{MAIL}contato@skinexpertpro.com</a><a href="https://www.instagram.com/skinexpertpro" class="ico">{IG}@skinexpertpro</a></div>
</div></div>
<div class="rodape-base"><span>© 2026 Skin Expert Pro</span><span>skinexpertpro.com</span></div>
</div></footer>'''

ASSINATURA = '''<div class="assin"><div class="av" aria-hidden="true">BB</div><div><div class="assin-nome">Revisado por Bruna Baezy</div>
<div class="assin-desc">Esteticista e cosmetóloga · <a href="https://www.instagram.com/brunabaezy">@brunabaezy</a></div></div></div>'''

CTA = f'''<div class="cta"><div class="cta-txt"><h2>Monte planos de skincare com base em ativos</h2>
<p>No Skin Expert Pro você encontra a ficha completa de cada ativo, os produtos que têm cada um e gera o plano da sua cliente em PDF. Teste 14 dias grátis.</p></div>
<a href="/#planos" class="btn">Testar grátis</a></div>'''


def pagina(titulo, descricao, caminho, corpo, menu, extra_head=''):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descricao)}">
<link rel="canonical" href="{SITE}{caminho}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descricao)}">
<meta property="og:url" content="{SITE}{caminho}">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="/img/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/img/icone-32.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500&amp;family=Inter:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/conteudo.css?v=1">
{extra_head}</head>
<body>
{topo(menu)}
{corpo}
{RODAPE}
</body>
</html>
'''


def escrever(rel, conteudo):
    p = RAIZ / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(conteudo)


def artigos_do_ativo(aid):
    return [a for a in ARTIGOS if aid in a['ativos']]


def relacionados(a, n=3):
    cls = set(a.get('classe') or [])
    cands = []
    for b in ativos:
        if b['id'] == a['id']:
            continue
        comum = len(cls & set(b.get('classe') or []))
        if comum:
            cands.append((-comum, -b['n'], b['nome'], b))
    return [c[-1] for c in sorted(cands)[:n]]


# ---------------- páginas de ativos ----------------
urls = ['/', '/ativos/', '/blog/']
for a in ativos:
    cam = f"/ativos/{a['id']}/"
    urls.append(cam)
    classes = ''.join(f'<span class="tag">{e(c)}</span>' for c in (a.get('classe') or []))
    fatos = [('Concentração de uso', a.get('dosagem')), ('pH da fórmula', a.get('ph')), ('Quando usar', periodo(a.get('periodo'))),
             ('Gestantes', a.get('gestantes_texto')), ('Vegano', a.get('vegano_texto')), ('No rótulo (INCI)', a.get('inci'))]
    fatos_html = ''.join(f'<div class="fato"><div class="fato-r">{r}</div><div class="fato-v">{e(v)}</div></div>' for r, v in fatos if v and not str(v).startswith('('))
    conta = ''
    if a['n'] > 0:
        conta = f'<div class="conta"><span class="conta-n">{a["n"]}</span> <span>{"produto" if a["n"] == 1 else "produtos"} do catálogo do Skin Expert Pro {"tem" if a["n"] == 1 else "têm"} {e(nome_curto(a["nome"]))} em quantidade relevante.</span></div>'
    rel = relacionados(a)
    rel_html = ''
    if rel:
        rel_html = '<h2>Ativos relacionados</h2><div class="rel">' + ''.join(
            f'<a href="/ativos/{b["id"]}/"><span class="rel-n">{e(b["nome"])}</span><span class="rel-d">{e(" · ".join((b.get("classe") or [])[:2]))}</span></a>' for b in rel) + '</div>'
    blog_html = ''
    arts = artigos_do_ativo(a['id'])
    if arts:
        blog_html = '<h2>No blog</h2>' + ''.join(f'<a class="post-link" href="/blog/{x["slug"]}/"><span class="eyebrow">{e(x["categoria"])}</span><span class="post-link-t">{e(x["titulo"])}</span></a>' for x in arts)
    cuidados = f'<h2>Cuidados e combinações</h2><p>{e(a["incompatibilidade"])}</p>' if a.get('incompatibilidade') else ''
    nota = e(a.get('nota') or '* Esses dados podem variar conforme o fornecedor, a forma do ingrediente e a formulação final.')
    resumo = re.split(r'(?<=\.)\s', a.get('mecanismo') or '')[0]
    descricao = f'{nome_curto(a["nome"])[0].upper()}{nome_curto(a["nome"])[1:]}: como age na pele, concentração, pH, uso na gestação e cuidados. {resumo}'[:158]
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": a['nome'], "inLanguage": "pt-BR",
                     "author": {"@type": "Person", "name": "Bruna Baezy", "jobTitle": "Esteticista e cosmetóloga"},
                     "publisher": {"@type": "Organization", "name": "Skin Expert Pro", "url": SITE}, "mainEntityOfPage": SITE + cam}, ensure_ascii=False)
    corpo = f'''<main class="wrap ativo-grid">
<article class="ativo-art">
<nav class="migalha" aria-label="Você está em"><a href="/">Início</a> › <a href="/ativos/">Dicionário de ativos</a> › {e(nome_curto(a["nome"]).capitalize() if nome_curto(a["nome"])[0].islower() else nome_curto(a["nome"]))}</nav>
<div class="eyebrow">Dicionário de ativos</div>
<h1>{e(a["nome"])}</h1>
<div class="tags">{classes}</div>
{ASSINATURA}
<div class="so-cel"><div class="fatos fatos-cel">{fatos_html}</div>{conta}</div>
<h2>Como age na pele</h2>
<p>{e(a.get("mecanismo") or "")}</p>
{cuidados}
{rel_html}
{blog_html}
{CTA}
</article>
<aside class="lateral"><div class="fatos">{fatos_html}</div>{conta}<p class="nota">{nota} Atualizado em {ATUALIZADO}.</p></aside>
</main>'''
    escrever(f"ativos/{a['id']}/index.html", pagina(f'{a["nome"]}: o que é, para que serve e como usar | Skin Expert Pro', descricao, cam, corpo, 'Dicionário de ativos',
                                                 f'<script type="application/ld+json">{ld}</script>\n'))

# ---------------- lista de ativos ----------------
letras = sorted({re.sub(r'[ÁÂÃÀ]', 'A', a['nome'][0].upper()).replace('É', 'E').replace('Í', 'I').replace('Ó', 'O').replace('Ú', 'U') for a in ativos})
cards = ''.join(f'''<a class="card-ativo" href="/ativos/{a["id"]}/" data-busca="{e((a["nome"] + " " + (a.get("inci") or "") + " " + " ".join(a.get("classe") or [])).lower())}">
<span class="card-ativo-n">{e(a["nome"])}</span><span class="card-ativo-c">{e(" · ".join((a.get("classe") or [])[:3]))}</span></a>''' for a in ativos)
lista = f'''<main class="wrap">
<section class="intro"><div class="eyebrow">Dicionário de ativos</div>
<h1>Os ativos dos cosméticos, <span class="destaque">explicados.</span></h1>
<p>{len(ativos)} fichas técnicas revisadas: como cada ativo age na pele, concentração, pH, uso na gestação e cuidados.</p>
<label class="busca"><span class="sr">Buscar ativo</span><input id="busca" type="search" placeholder="Buscar por nome, INCI ou classe…" autocomplete="off"></label></section>
<div class="grade-ativos" id="lista">{cards}</div>
<p id="vazio" class="vazio" hidden>Nenhum ativo encontrado.</p>
{CTA}
</main>
<script>
(function(){{var i=document.getElementById('busca'),c=[].slice.call(document.querySelectorAll('.card-ativo')),v=document.getElementById('vazio');
function n(s){{return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();}}
i.addEventListener('input',function(){{var q=n(i.value.trim()),k=0;c.forEach(function(el){{var ok=!q||n(el.getAttribute('data-busca')).indexOf(q)>-1;el.hidden=!ok;if(ok)k++;}});v.hidden=k>0;}});}})();
</script>'''
escrever('ativos/index.html', pagina('Dicionário de ativos cosméticos | Skin Expert Pro',
                                     f'Fichas técnicas de {len(ativos)} ativos cosméticos: mecanismo de ação, concentração, pH, uso na gestação e cuidados. Revisado por esteticista e cosmetóloga.',
                                     '/ativos/', lista, 'Dicionário de ativos'))

# ---------------- blog ----------------
arts = sorted(ARTIGOS, key=lambda x: x['data'], reverse=True)
cards_blog = ''.join(f'''<a class="card-blog" href="/blog/{x["slug"]}/"><div class="capa" style="background:{x["cor"]}"><span class="tag">{e(x["categoria"])}</span></div>
<div class="corpo"><span class="cat">{e(x["categoria"])}</span><h3>{e(x["titulo"])}</h3><p>{e(x["resumo"])}</p><span class="meta">Bruna Baezy · {x["leitura"]} de leitura</span></div></a>''' for x in arts)
blog = f'''<main class="wrap">
<section class="intro"><div class="eyebrow">Blog Skin Expert Pro</div>
<h1>Ciência dos ativos, <span class="destaque">sem achismo.</span></h1>
<p>Artigos para profissionais da estética que querem entender a composição dos cosméticos e indicar com segurança.</p></section>
<h2 class="subtit">Mais recentes</h2>
<div class="grade-blog">{cards_blog}</div>
</main>'''
escrever('blog/index.html', pagina('Blog | Skin Expert Pro', 'Artigos sobre ativos cosméticos e composição de produtos para profissionais da estética.', '/blog/', blog, 'Blog'))

for x in arts:
    cam = f"/blog/{x['slug']}/"
    urls.append(cam)
    citados = ''.join(f'<a class="tag" href="/ativos/{i}/">{e(por_id[i]["nome"])}</a>' for i in x['ativos'] if i in por_id)
    ld = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": x['titulo'], "datePublished": x['data'], "inLanguage": "pt-BR",
                     "author": {"@type": "Person", "name": "Bruna Baezy", "jobTitle": "Esteticista e cosmetóloga"},
                     "publisher": {"@type": "Organization", "name": "Skin Expert Pro", "url": SITE}, "mainEntityOfPage": SITE + cam}, ensure_ascii=False)
    corpo = f'''<main class="wrap artigo">
<nav class="migalha" aria-label="Você está em"><a href="/blog/">Blog</a> › {e(x["categoria"])}</nav>
<span class="tag">{e(x["categoria"])}</span>
<h1>{e(x["titulo"])}</h1>
<p class="lead">{e(x["resumo"])}</p>
<div class="artigo-meta">{ASSINATURA}<span>{x["data_txt"]} · {x["leitura"]} de leitura</span></div>
<div class="texto">{x["corpo"]}</div>
<div class="citados"><div class="citados-t">Ativos citados neste artigo</div><div class="tags">{citados}</div></div>
{CTA}
</main>'''
    escrever(f"blog/{x['slug']}/index.html", pagina(f'{x["titulo"]} | Skin Expert Pro', x['resumo'], cam, corpo, 'Blog', f'<script type="application/ld+json">{ld}</script>\n'))

# ---------------- sitemap / robots ----------------
escrever('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
         ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
escrever('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print(f'{len(ativos)} ativos, {len(arts)} artigo(s), {len(urls)} URLs no sitemap')
