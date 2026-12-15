"""Artigos do blog. Cada artigo vira /blog/<slug>/.
"ativos" = ids das fichas citadas (aparecem no fim do artigo e no "No blog" de cada ficha)."""

ARTIGOS = [
    {
        'slug': 'colageno-no-creme',
        'titulo': 'Colágeno no creme funciona? O que a fórmula entrega de verdade',
        'categoria': 'Mitos',
        'resumo': 'O colágeno do creme não chega à derme nem repõe o colágeno da pele, mas hidrata e suaviza a superfície. Veja o que ele faz de fato e quais ativos têm evidência para estimular o colágeno próprio.',
        'data': '2026-12-15',
        'data_txt': '15 dez 2026',
        'leitura': '5 min',
        'cor': '#A1463F',
        'ativos': ['colageno', 'retinol', 'retinal', 'vitamina-c', 'peptideos', 'ghk-cu', 'acido-hialuronico'],
        'corpo': '''<p>“Creme com colágeno para repor o colágeno que a pele perde.” A promessa aparece em rótulos, vitrines e perguntas de cabine. A resposta curta: o colágeno do creme não vira colágeno da sua pele. Mas isso não quer dizer que ele seja inútil. Ele só faz outra coisa, e vale saber exatamente o quê para indicar o produto certo.</p>
<h2>Por que o colágeno do creme não chega à derme</h2>
<p>O <a href="/ativos/colageno/">colágeno</a> é a principal proteína estrutural da derme. Suas fibras dão resistência e firmeza, e a produção cai com a idade e com a exposição solar. O problema está no tamanho da molécula. Uma molécula de colágeno inteira pesa na casa de centenas de milhares de daltons, enquanto a pele íntegra deixa passar, com alguma facilidade, substâncias de até cerca de 500 daltons. Essa referência, conhecida como “regra dos 500 daltons”, vem da farmacologia dérmica e explica por que o colágeno aplicado fica na superfície.</p>
<p>E mesmo que chegasse à derme, o colágeno de fora não se encaixaria nas fibras da pele. Quem produz e organiza o colágeno são os fibroblastos. Por isso a pergunta útil não é “como colocar colágeno na pele”, e sim “como estimular o fibroblasto a produzir mais”.</p>
<h2>O que o colágeno faz no creme</h2>
<p>Na superfície, o colágeno forma um filme que segura água. O resultado é uma pele mais macia, mais lisa ao toque e com linhas finas de desidratação menos aparentes. É um efeito real, mas temporário e cosmético, parecido com o de outros umectantes filmogênicos, como o <a href="/ativos/acido-hialuronico/">ácido hialurônico</a> de alto peso molecular.</p>
<p>O colágeno hidrolisado é a versão “quebrada” em peptídeos e aminoácidos menores, ricos em glicina, prolina e hidroxiprolina. Por ser menor, ele hidrata melhor as camadas superficiais do estrato córneo e tem boa ação umectante. Alguns fornecedores de colágeno marinho hidrolisado de baixo peso molecular afirmam que ele estimula a síntese de colágeno. Esses dados, até aqui, vêm do próprio fabricante, sem estudos independentes que os confirmem. Vale ler com cautela.</p>
<p>No rótulo, procure <b>Collagen</b>, <b>Hydrolyzed Collagen</b> ou <b>Soluble Collagen</b> na lista INCI. A posição na lista ajuda a estimar a concentração: as faixas usuais ficam entre 0,5% e 5%.</p>
<h2>Quem estimula o colágeno de verdade</h2>
<p>Se o objetivo é firmeza e melhora de rugas a médio prazo, os ativos com evidência são outros:</p>
<ul>
<li><b>Retinoides (<a href="/ativos/retinol/">retinol</a>, <a href="/ativos/retinal/">retinal</a>):</b> convertidos em ácido retinoico na pele, estimulam a síntese de colágeno e reduzem as enzimas que o degradam (metaloproteinases). São o padrão de referência, mas pedem introdução gradual, uso noturno, protetor solar diário e não são indicados na gestação e na amamentação.</li>
<li><b><a href="/ativos/vitamina-c/">Vitamina C</a> (ácido ascórbico):</b> é cofator das enzimas que estabilizam a fibra de colágeno, além de antioxidante. Funciona em pH baixo (2,5 a 3,5) e oxida com facilidade: embalagem e armazenamento importam.</li>
<li><b><a href="/ativos/peptideos/">Peptídeos</a> sinalizadores e <a href="/ativos/ghk-cu/">peptídeo de cobre (GHK-Cu)</a>:</b> enviam ao fibroblasto o sinal para produzir colágeno, elastina e glicosaminoglicanos. O efeito depende do peptídeo, da concentração e da penetração. O GHK-Cu não deve ser usado na mesma aplicação que vitamina C pura ou ácidos.</li>
</ul>
<p>O colágeno pode entrar nessa rotina como coadjuvante de hidratação, nunca como o ativo principal para firmeza.</p>
<h2>E o colágeno em cápsula?</h2>
<p>É outra conversa. Ingerido, o colágeno hidrolisado é digerido e parte dos peptídeos chega à circulação. Há estudos clínicos mostrando melhora de elasticidade e hidratação da pele com a suplementação, embora muitos sejam financiados por fabricantes e com resultados modestos. A indicação de suplemento cabe ao médico ou nutricionista, mas a profissional da estética pode explicar à cliente que creme e cápsula atuam de formas diferentes.</p>
<h2>Pontos de atenção</h2>
<p>O colágeno quase não tem incompatibilidades com outros ativos e pode ser usado na gestação, em uso cosmético. Dois cuidados: a origem (bovina, suína ou marinha) importa para clientes veganas ou com restrição religiosa, e o colágeno marinho pede atenção em quem tem alergia a peixe.</p>
<div class="na-pratica"><div class="eyebrow">Na prática</div><p>Quando a cliente pedir “um creme com colágeno para firmeza”, explique que ele hidrata e suaviza a superfície, mas não repõe colágeno. Para firmeza, monte a rotina com retinoide à noite e vitamina C ou peptídeos de dia, com protetor solar. O colágeno entra como hidratante complementar, e vale perguntar sobre alergia a peixe antes de indicar fórmulas com colágeno marinho.</p></div>''',
    },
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
