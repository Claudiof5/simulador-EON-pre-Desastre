# Apresentação da defesa (pt-BR)

`../TCC_apresentacao.pptx` é gerado por `deck.js` (pptxgenjs). Para usar no Google Slides, envie o .pptx ao Drive e abra com o Google Slides.

## Regerar

Da raiz do repositório:

```bash
# 1. só na primeira vez: instalar o pptxgenjs em apresentacao/node_modules
(cd apresentacao && npm install)

# 2. se mudou algum dado: refazer os gráficos e figuras (PNG em apresentacao/img/)
.venv/bin/python apresentacao/charts.py      # gráficos de resultados, com IC 95%
.venv/bin/python apresentacao/new_figs.py    # 5 provedores sobre a USNET e alocação de uma requisição
.venv/bin/python apresentacao/rede_exemplo.py # rede de exemplo do slide 2
.venv/bin/python apresentacao/formula.py     # fórmula da reserva por demanda (slide 12)

# 3. gerar o .pptx (sobrescreve ../TCC_apresentacao.pptx)
(cd apresentacao && npm run slides)

# 4. exportar o PDF de prévia pelo Keynote (sobrescreve ../TCC_apresentacao_preview.pdf)
(cd apresentacao && npm run preview)

# 3 e 4 de uma vez
(cd apresentacao && npm run tudo)
```

## Editar os textos

Todos os textos e as notas do apresentador vêm de **`slides_texto.json`**. Edite o valor e rode `npm run slides`.

- Chaves: `"6"` é o slide 6; `text1`, `text2`… são as caixas de texto, de cima para baixo e da esquerda para a direita; `notas` é a nota do apresentador.
- Listas com marcadores: um item por linha (`\n` entre os itens).
- Capa (`"1"` → `text2`): uma linha por `\n`; a terceira linha (o nome) sai em negrito, e uma linha só com espaço vira um espaçamento.
- **Edite só os valores.** Cada chave está presa a uma posição no `deck.js`, então criar ou apagar chaves não muda o slide: o gerador avisa se faltar alguma. Para tirar uma caixa de texto ou criar uma nova, é preciso mexer no `deck.js`.
- Textos bem mais longos que os atuais podem não caber na caixa; confira o slide depois.

Posições, cores, figuras e textos alternativos das imagens ficam em `deck.js`. Gerar de novo apaga edições feitas à mão no PowerPoint ou no Google Slides.

## Outras fontes

- `topo_pt.py`: topologia com legenda em português (`.venv/bin/python apresentacao/topo_pt.py <pasta> apresentacao/img/topologia.png`).
- `tikz/*.tex`: figuras TikZ do artigo com rótulos em português (sistema, linha do tempo, mecanismo). Compilar com pdflatex e recortar a imagem para `img/`.
- `deck.js` usa `applyTheme` da skill de slides do Claude (caminho no topo do arquivo). Sem ela, troque a chamada `applyTheme(...)` por nada: as cores do tema voltam à paleta padrão.
- `FALA_E_PERGUNTAS.md`: roteiro de fala por slide e perguntas prováveis da banca.
- `slides_texto.json`: fonte de todos os textos e notas, por slide.
