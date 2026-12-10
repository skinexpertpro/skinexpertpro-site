"""Artigos do blog. Cada artigo vira /blog/<slug>/.
"ativos" = ids das fichas citadas (aparecem no fim do artigo e no "No blog" de cada ficha)."""

ARTIGOS = [
    {
        'slug': 'sulfato-sls-sles',
        'titulo': 'Sulfato é vilão? A diferença entre SLS e SLES',
        'categoria': 'Ingredientes',
        'resumo': 'Os dois limpam e fazem espuma, mas um irrita bem mais que o outro. Entender a diferença ajuda a indicar o limpador certo para cada pele.',
        'data': '2026-12-10',
        'data_txt': '10 dez 2026',
        'leitura': '6 min',
        'cor': '#6B1E2E',
        'ativos': ['lauril-eter-sulfato-sodio', 'cocamidopropil-betaina', 'glucosideos-tensoativos'],
        'corpo': '''<p>“Sem sulfato” virou argumento de venda, mas sulfato não é tudo igual. No rótulo, os dois mais comuns são o <b>lauril sulfato de sódio (SLS)</b> e o <b>lauril éter sulfato de sódio (SLES)</b>, e eles se comportam de forma bem diferente na pele.</p>
<h2>O SLS: forte e irritante</h2>
<p>É uma molécula pequena, que penetra no estrato córneo e desorganiza os lipídios da barreira. É tão previsível nisso que a dermatologia usa o SLS como irritante padrão em estudos de barreira cutânea. Hoje quase não aparece no skincare facial.</p>
<h2>O SLES: a versão mais suave</h2>
<p>O “eth” do nome indica etoxilação, que deixa a molécula maior e bem menos irritante. É o sulfato mais usado em sabonetes e géis de limpeza. Em pele oleosa costuma ir bem; em pele seca, sensível ou com dermatite, pode ressecar com o uso frequente.</p>
<div class="na-pratica"><div class="eyebrow">Na prática</div><p>Olhe a posição do sulfato e o que vem junto. SLES com <a href="/ativos/cocamidopropil-betaina/">cocamidopropil betaína</a> ou <a href="/ativos/glucosideos-tensoativos/">glucosídeos</a> e umectantes é bem mais suave que o sulfato sozinho.</p></div>
<p>E “sem sulfato” não significa automaticamente mais suave: depende de quais tensoativos entraram no lugar e em que quantidade.</p>''',
    },
]
