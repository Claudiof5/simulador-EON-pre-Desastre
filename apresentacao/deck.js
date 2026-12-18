// Slides da defesa do TCC (pt-BR), 16:9, para importar no Google Slides.
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(
  "/Users/claudiodefariadantas/.claude/skills/synced/46847971-6adc-41fa-9160-bb917af46c3b_cbee390f-7e17-4b09-8b3e-3a5b81c88aac/pptx/scripts/apply_theme.js"
);

// Textos e notas vêm de slides_texto.json (chaves por slide: text1, text2, ..., notas).
const TX = require("./slides_texto.json");
function t(n, k) {
  const v = TX[String(n)] && TX[String(n)][k];
  if (v === undefined) throw new Error(`slides_texto.json: falta o texto ${k} do slide ${n}`);
  return v;
}
// Corpo da capa: uma linha por \n; a terceira linha (o nome) em negrito, linha vazia como espaço
function capaCorpo(texto) {
  const linhas = texto.split("\n");
  return linhas.map((l, i) => ({ text: l || " ", options: { breakLine: i < linhas.length - 1,
    ...(i === 2 ? { bold: true } : {}), ...(l.trim() === "" ? { fontSize: 8 } : {}) } }));
}

const IMG = path.join(__dirname, "img");
const OUT = process.argv[2] || path.join(__dirname, "TCC_apresentacao.pptx");

// Navy domina; âmbar = alerta e números-chave; verde-azulado = cooperação; vermelho = desastre
const THEME = {
  name: "TCC EON",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "1B2235", lt1: "FFFFFF", dk2: "2E3A59", lt2: "EEF1F6",
    accent1: "E09F3E", accent2: "2A9D8F", accent3: "C0392B",
    accent4: "3D5A80", accent5: "8D99AE", accent6: "F4D35E",
    hlink: "3D5A80", folHlink: "8D99AE",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.author = "Cláudio de Faria Dantas";
pres.title = "Reserva cooperativa de espectro na janela de aviso de desastres";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

// ---------- layouts ----------
pres.defineSlideMaster({
  title: "CAPA",
  background: { color: C.text1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.1, w: 8.8, h: 1.9,
      fontSize: 32, bold: true, color: C.background1, valign: "bottom", align: "left" }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.15, w: 8.8, h: 1.6,
      fontSize: 16, color: C.background2, valign: "top", align: "left" }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTEUDO",
  background: { color: C.background1 },
  slideNumber: { x: 9.15, y: 5.22, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.28, w: 9.0, h: 0.75,
      fontSize: 26, bold: true, color: C.text1, valign: "middle", align: "left" }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "ESCURO",
  background: { color: C.text1 },
  slideNumber: { x: 9.15, y: 5.22, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.28, w: 9.0, h: 0.75,
      fontSize: 26, bold: true, color: C.background1, valign: "middle", align: "left" }, text: "" } },
  ],
});

// ---------- helpers ----------
let nObj = 0;
const nome = (p) => `${p}_${++nObj}`;

function texto(slide, t, o) {
  slide.addText(t, { isTextBox: true, margin: 0, fontSize: 15, color: C.text1, valign: "top",
    objectName: nome("texto"), ...o });
}

function bullets(slide, itens, o) {
  slide.addText(
    itens.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: i < itens.length - 1 } })),
    { isTextBox: true, margin: 0, fontSize: 15, color: C.text1, valign: "top", paraSpaceAfter: 8,
      objectName: nome("lista"), ...o });
}

// Cartão: fundo suave + círculo numerado (motivo visual do deck)
function cartao(slide, { x, y, w, h, n, titulo, corpo, cor = C.accent4, fundo = C.background2 }) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fundo }, line: { type: "none" },
    rectRadius: 0.08, objectName: nome("cartao") });
  slide.addShape(pres.shapes.OVAL, { x: x + 0.18, y: y + 0.18, w: 0.42, h: 0.42, fill: { color: cor },
    line: { type: "none" }, objectName: nome("circulo") });
  slide.addText(String(n), { isTextBox: true, x: x + 0.18, y: y + 0.18, w: 0.42, h: 0.42, margin: 0,
    align: "center", valign: "middle", fontSize: 14, bold: true, color: C.background1, objectName: nome("num") });
  slide.addText(titulo, { isTextBox: true, x: x + 0.72, y: y + 0.16, w: w - 0.9, h: 0.46, margin: 0,
    valign: "middle", fontSize: 14, bold: true, color: C.text1, objectName: nome("cartao_titulo") });
  if (corpo) slide.addText(corpo, { isTextBox: true, x: x + 0.2, y: y + 0.68, w: w - 0.4, h: h - 0.78,
    margin: 0, valign: "top", fontSize: 12, color: C.text2, objectName: nome("cartao_corpo") });
}

// Número grande + rótulo
function destaque(slide, { x, y, w, valor, rotulo, cor = C.accent1, tam = 40, h = 0.75 }) {
  slide.addText(valor, { isTextBox: true, x, y, w, h, margin: 0, fontSize: tam, bold: true, color: cor,
    valign: "bottom", objectName: nome("valor") });
  slide.addText(rotulo, { isTextBox: true, x, y: y + h + 0.04, w, h: 0.55, margin: 0, fontSize: 12,
    color: C.text2, valign: "top", objectName: nome("rotulo") });
}

function imagem(slide, arq, { x, y, w, razao, alt }) {
  slide.addImage({ path: path.join(IMG, arq), x, y, w, h: w / razao, altText: alt, objectName: nome("figura") });
}

// ---------- 1. capa ----------
pres.addSection({ title: "Abertura" });
let s = pres.addSlide({ masterName: "CAPA", sectionTitle: "Abertura" });
s.addText(t(1, "text1"),
  { placeholder: "title" });
s.addText(capaCorpo(t(1, "text2")), { placeholder: "body" });
s.addShape(pres.shapes.OVAL, { x: 0.6, y: 0.55, w: 0.42, h: 0.42, fill: { color: C.accent1 }, line: { type: "none" },
  objectName: "capa_circulo1" });
s.addShape(pres.shapes.OVAL, { x: 1.12, y: 0.55, w: 0.42, h: 0.42, fill: { color: C.accent2 }, line: { type: "none" },
  objectName: "capa_circulo2" });
s.addShape(pres.shapes.OVAL, { x: 1.64, y: 0.55, w: 0.42, h: 0.42, fill: { color: C.accent3 }, line: { type: "none" },
  objectName: "capa_circulo3" });
s.addNotes(t(1, "notas"));

// ---------- 2. fundamentos: espectro e alocação ----------
pres.addSection({ title: "Fundamentos" });
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Fundamentos" });
s.addText(t(2, "text1"), { placeholder: "title" });
imagem(s, "alocacao.png", { x: 0.3, y: 1.05, w: 6.0, razao: 2.4,
  alt: "Caminho de três enlaces. Sem continuidade, o First-Fit pegaria o primeiro bloco de 3 em cada enlace: A–B 3 a 5, B–C e C–D 6 a 8. Sem contiguidade, os 3 primeiros slots livres: A–B 3, 4 e 5; B–C 2, 6 e 7; C–D 1, 3 e 6. Com as duas regras, a nova requisição de 3 slots fica nos slots 9 a 11, o primeiro bloco livre nos três enlaces" });
imagem(s, "rede_exemplo.png", { x: 0.5, y: 3.6, w: 2.4, razao: 1.4387,
  alt: "Rede de seis nós A a F: o caminho escolhido A-B-C-D, cujos enlaces aparecem na figura de slots, e outro caminho candidato A-E-F-D" });
bullets(s, t(2, "text2").split("\n"), { x: 6.5, y: 1.25, w: 3.1, h: 3.9, fontSize: 13, paraSpaceAfter: 6 });
texto(s, t(2, "text3"),
  { x: 3.2, y: 3.8, w: 3.1, h: 1.3, fontSize: 13, color: C.text2 });
s.addNotes(t(2, "notas"));

// ---------- 3. literatura ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Fundamentos" });
s.addText(t(3, "text1"), { placeholder: "title" });
cartao(s, { x: 0.5, y: 1.15, w: 2.9, h: 1.75, n: 1, titulo: t(3, "text2"), cor: C.accent5,
  corpo: t(3, "text5") });
cartao(s, { x: 3.55, y: 1.15, w: 2.9, h: 1.75, n: 2, titulo: t(3, "text3"), cor: C.accent1, fundo: "FBEFDA",
  corpo: t(3, "text6") });
texto(s, t(3, "text8"), { x: 3.75, y: 2.45, w: 2.5, h: 0.3, fontSize: 12, bold: true, color: C.accent1 });
cartao(s, { x: 6.6, y: 1.15, w: 2.9, h: 1.75, n: 3, titulo: t(3, "text4"), cor: C.accent4,
  corpo: t(3, "text7") });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 3.1, w: 9.0, h: 2.0, fill: { color: C.text1 },
  line: { type: "none" }, rectRadius: 0.08, objectName: "literatura_lacuna" });
texto(s, t(3, "text9"), { x: 0.8, y: 3.28, w: 8.4, h: 0.35, fontSize: 14, bold: true, color: C.accent1 });
texto(s, t(3, "text10"),
  { x: 0.8, y: 3.7, w: 8.4, h: 1.3, fontSize: 14, color: C.background1 });
s.addNotes(t(3, "notas"));

// ---------- 3. um dono, vários inquilinos ----------
pres.addSection({ title: "Cenário" });
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Cenário" });
s.addText(t(4, "text1"), { placeholder: "title" });
imagem(s, "sistema.png", { x: 0.5, y: 1.15, w: 9.0, razao: 4.244,
  alt: "Modelo do sistema: InP dono da rede, overlays de dois provedores, zona de desastre e destinos da migração" });
cartao(s, { x: 0.5, y: 3.5, w: 2.9, h: 1.55, n: 1, titulo: t(4, "text2"),
  corpo: t(4, "text5") });
cartao(s, { x: 3.55, y: 3.5, w: 2.9, h: 1.55, n: 2, titulo: t(4, "text3"),
  corpo: t(4, "text6") });
cartao(s, { x: 6.6, y: 3.5, w: 2.9, h: 1.55, n: 3, titulo: t(4, "text4"),
  corpo: t(4, "text7"), cor: C.accent3 });
s.addNotes(t(4, "notas"));

// ---------- 4. a topologia ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Cenário" });
s.addText(t(5, "text1"), { placeholder: "title" });
imagem(s, "topologia.png", { x: 0.4, y: 1.05, w: 5.6, razao: 1.361,
  alt: "Topologia USNET com 24 nós e 43 enlaces, comprimentos em km; o nó 9 e seus enlaces em vermelho" });
destaque(s, { x: 6.4, y: 1.15, w: 1.5, valor: t(5, "text2"), rotulo: t(5, "text4") });
destaque(s, { x: 8.0, y: 1.15, w: 1.5, valor: t(5, "text3"), rotulo: t(5, "text5") });
destaque(s, { x: 6.4, y: 2.5, w: 3.1, valor: t(5, "text6"), rotulo: t(5, "text7"), tam: 30, h: 0.6 });
texto(s, t(5, "text8"),
  { x: 6.4, y: 3.65, w: 3.1, h: 1.4, fontSize: 13, color: C.text2 });
s.addNotes(t(5, "notas"));

// ---------- 5. provedores sobre a USNET ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Cenário" });
s.addText(t(6, "text1"), { placeholder: "title" });
imagem(s, "provedores.png", { x: 0.35, y: 1.0, w: 7.2, razao: 1.7857,
  alt: "Overlays dos 5 provedores de um cenário sobre a USNET, com datacenters no nó 9 e destinos da migração, e um painel com quantos provedores usam cada enlace" });
destaque(s, { x: 7.75, y: 1.15, w: 1.9, valor: t(6, "text2"), rotulo: t(6, "text3"), cor: C.accent2, tam: 34, h: 0.6 });
destaque(s, { x: 7.75, y: 2.6, w: 1.9, valor: t(6, "text4"), rotulo: t(6, "text5"), cor: C.accent3, tam: 34, h: 0.6 });
s.addNotes(t(6, "notas"));

// ---------- 6. o desastre e a disputa ----------
pres.addSection({ title: "Problema" });
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Problema" });
s.addText(t(7, "text1"), { placeholder: "title" });
imagem(s, "linha_tempo.png", { x: 0.3, y: 1.3, w: 5.7, razao: 3.436,
  alt: "Linha do tempo: cada provedor descobre a ameaça num instante diferente e migra até a falha em t_d" });
bullets(s, t(7, "text2").split("\n"), { x: 6.1, y: 1.2, w: 3.5, h: 3.9, fontSize: 13, paraSpaceAfter: 6 });
texto(s, t(7, "text3"),
  { x: 0.4, y: 3.5, w: 5.5, h: 0.9, fontSize: 17, bold: true, color: C.accent1 });
s.addNotes(t(7, "notas"));

// ---------- 7. tentativa 1 ----------
pres.addSection({ title: "Solução" });
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Solução" });
s.addText(t(8, "text1"), { placeholder: "title" });
imagem(s, "g_referencia.png", { x: 0.5, y: 1.2, w: 5.0, razao: 1.3158,
  alt: "Fração migrada média com IC 95%: 59,4% com First-Fit comum e 67,2% com roteamento ciente do desastre" });
destaque(s, { x: 6.0, y: 1.3, w: 3.5, valor: t(8, "text2"), rotulo: t(8, "text3") });
texto(s, t(8, "text4"),
  { x: 6.0, y: 2.85, w: 3.5, h: 2.2, fontSize: 14, color: C.text2 });
s.addNotes(t(8, "notas"));

// ---------- 8. tentativa 2 ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Solução" });
s.addText(t(9, "text1"), { placeholder: "title" });
cartao(s, { x: 0.5, y: 1.2, w: 5.2, h: 1.25, n: 1, titulo: t(9, "text3"),
  corpo: t(9, "text4") });
cartao(s, { x: 0.5, y: 2.6, w: 5.2, h: 1.25, n: 2, titulo: t(9, "text6"), cor: C.accent3,
  corpo: t(9, "text8") });
cartao(s, { x: 0.5, y: 4.0, w: 5.2, h: 1.1, n: 3, titulo: t(9, "text9"), cor: C.accent5,
  corpo: t(9, "text10") });
destaque(s, { x: 6.2, y: 1.3, w: 3.3, valor: t(9, "text2"), rotulo: t(9, "text5") });
texto(s, t(9, "text7"),
  { x: 6.2, y: 2.75, w: 3.3, h: 2.3, fontSize: 14, bold: true, color: C.text1 });
s.addNotes(t(9, "notas"));

// ---------- 9. tentativa 3: proposta (onde reservar) ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Solução" });
s.addText(t(10, "text1"), { placeholder: "title" });
imagem(s, "mecanismo_a.png", { x: 0.5, y: 1.2, w: 4.6, razao: 1.693,
  alt: "Exemplo: com A e B no grupo, o enlace w-u pode ser reservado; o enlace de saída s-w não, porque C o usa" });
cartao(s, { x: 5.4, y: 1.15, w: 4.1, h: 1.25, n: 1, titulo: t(10, "text2"),
  corpo: t(10, "text3") });
cartao(s, { x: 5.4, y: 2.55, w: 4.1, h: 1.25, n: 2, titulo: t(10, "text4"),
  corpo: t(10, "text5"), cor: C.accent2 });
cartao(s, { x: 5.4, y: 3.95, w: 4.1, h: 1.25, n: 3, titulo: t(10, "text6"),
  corpo: t(10, "text7"), cor: C.accent1 });
s.addNotes(t(10, "notas"));

// ---------- 9b. primeira ideia: reserva fixa ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Solução" });
s.addText(t(11, "text1"), { placeholder: "title" });
texto(s, t(11, "text2"),
  { x: 0.5, y: 1.05, w: 9.0, h: 0.85, fontSize: 15, color: C.text2 });
{
  const n = 20, x0 = 0.5, larg = 9.0, gap = 0.04, wSlot = (larg - gap * (n - 1)) / n, nRes = 11, nLivre = n - nRes;
  for (let k = 0; k < n; k++) {
    s.addShape(pres.shapes.RECTANGLE, { x: x0 + k * (wSlot + gap), y: 2.15, w: wSlot, h: 0.5,
      fill: { color: k >= nLivre ? C.accent1 : C.background2 }, line: { type: "none" }, objectName: `slot_${k + 1}` });
  }
  const xDiv = x0 + nLivre * (wSlot + gap) - gap / 2;
  texto(s, t(11, "text3"), { x: x0, y: 2.7, w: xDiv - x0, h: 0.35, fontSize: 13, color: C.text2, align: "center" });
  texto(s, t(11, "text4"), { x: xDiv, y: 2.7, w: x0 + larg - xDiv, h: 0.35, fontSize: 13, bold: true, color: C.accent1, align: "center" });
}
cartao(s, { x: 0.5, y: 3.4, w: 4.35, h: 1.35, n: 1, titulo: t(11, "text5"),
  corpo: t(11, "text7"), cor: C.accent3 });
cartao(s, { x: 5.15, y: 3.4, w: 4.35, h: 1.35, n: 2, titulo: t(11, "text6"),
  corpo: t(11, "text8"), cor: C.accent3 });
s.addNotes(t(11, "notas"));

// ---------- 10. quanto reservar: reserva adaptativa ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Solução" });
s.addText(t(12, "text1"), { placeholder: "title" });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.05, w: 9.0, h: 1.85, fill: { color: C.text1 },
  line: { type: "none" }, rectRadius: 0.08, objectName: "regra_reserva" });
imagem(s, "formula_reserva.png", { x: 0.85, y: 1.08, w: 8.3, razao: 5.6,
  alt: "nu_o(t) = teto da parte positiva de (D_o menos M_o(t)) dividida por ((t_d menos t) vezes kappa_o vezes C); R_e(t) = mínimo entre F e o maior nu_o(t) entre os membros o em cl(e)" });
texto(s, t(12, "text2"),
  { x: 0.75, y: 2.58, w: 8.5, h: 0.26, fontSize: 12, color: C.accent1, align: "center", valign: "middle" });
bullets(s, t(12, "text3").split("\n"), { x: 1.0, y: 3.05, w: 8.0, h: 2.1, fontSize: 15, paraSpaceAfter: 5 });
s.addNotes(t(12, "notas"));

// ---------- 11. avaliação e métricas ----------
pres.addSection({ title: "Resultados" });
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(13, "text1"), { placeholder: "title" });
destaque(s, { x: 0.5, y: 1.1, w: 1.6, valor: t(13, "text2"), rotulo: t(13, "text7"), tam: 30, h: 0.6 });
destaque(s, { x: 2.3, y: 1.1, w: 1.6, valor: t(13, "text3"), rotulo: t(13, "text8"), tam: 30, h: 0.6 });
destaque(s, { x: 4.1, y: 1.1, w: 1.6, valor: t(13, "text4"), rotulo: t(13, "text9"), tam: 30, h: 0.6 });
destaque(s, { x: 5.9, y: 1.1, w: 1.6, valor: t(13, "text5"), rotulo: t(13, "text10"), tam: 30, h: 0.6 });
destaque(s, { x: 7.7, y: 1.1, w: 1.8, valor: t(13, "text6"), rotulo: t(13, "text11"), tam: 30, h: 0.6, cor: C.accent2 });
cartao(s, { x: 0.5, y: 2.35, w: 2.9, h: 1.95, n: 1, titulo: t(13, "text12"), cor: C.accent2,
  corpo: t(13, "text15") });
cartao(s, { x: 3.55, y: 2.35, w: 2.9, h: 1.95, n: 2, titulo: t(13, "text13"), cor: C.accent3,
  corpo: t(13, "text16") });
cartao(s, { x: 6.6, y: 2.35, w: 2.9, h: 1.95, n: 3, titulo: t(13, "text14"),
  corpo: t(13, "text17") });
texto(s, t(13, "text18"),
  { x: 0.5, y: 4.55, w: 9.0, h: 0.45, fontSize: 14, color: C.text2 });
s.addNotes(t(13, "notas"));

// ---------- 11. ganho vs grupo ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(14, "text1"), { placeholder: "title" });
imagem(s, "g_ganho_k.png", { x: 0.5, y: 1.15, w: 5.6, razao: 1.4177,
  alt: "Ganho na fração migrada por tamanho do grupo: cooperativa 0; 0,3; 0,7; 1,7; 3,6; 8,8 pp; os 5 reservando cada um sozinho: 1,3 pp" });
destaque(s, { x: 6.5, y: 1.3, w: 3.0, valor: t(14, "text2"), rotulo: t(14, "text3"), cor: C.accent2 });
destaque(s, { x: 6.5, y: 2.75, w: 3.0, valor: t(14, "text4"), rotulo: t(14, "text5"), tam: 30, h: 0.6 });
texto(s, t(14, "text6"),
  { x: 6.5, y: 4.05, w: 3.0, h: 0.8, fontSize: 13, color: C.text2 });
s.addNotes(t(14, "notas"));

// ---------- 11b. entrar no grupo ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(15, "text1"), { placeholder: "title" });
imagem(s, "g_adesao.png", { x: 0.4, y: 1.1, w: 5.9, razao: 1.4937,
  alt: "Efeito de entrar no grupo, por tamanho do grupo: ganho na própria migração de 1,5 a 9,1 pp e aumento do bloqueio do próprio tráfego de fundo de 0,5 a 3,4 pp" });
destaque(s, { x: 6.5, y: 1.3, w: 3.0, valor: t(15, "text2"), rotulo: t(15, "text3"), cor: C.accent2 });
destaque(s, { x: 6.5, y: 2.75, w: 3.0, valor: t(15, "text4"), rotulo: t(15, "text5"), tam: 30, h: 0.6, cor: C.accent3 });
texto(s, t(15, "text6"),
  { x: 6.5, y: 4.05, w: 3.0, h: 0.9, fontSize: 13, color: C.text2 });
s.addNotes(t(15, "notas"));

// ---------- 12. por quê ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(16, "text1"), { placeholder: "title" });
imagem(s, "g_enlaces.png", { x: 0.5, y: 1.15, w: 5.4, razao: 1.3671,
  alt: "Enlaces reservados em média: 0,4; 1,1; 2,1; 4,1; 8,5 para grupos de 1 a 5 provedores; 2,2 quando os 5 reservam cada um sozinho" });
cartao(s, { x: 6.3, y: 1.2, w: 3.2, h: 1.75, n: 1, titulo: t(16, "text2"),
  corpo: t(16, "text3"), cor: C.accent2 });
cartao(s, { x: 6.3, y: 3.15, w: 3.2, h: 1.95, n: 2, titulo: t(16, "text4"),
  corpo: t(16, "text5"), cor: C.accent1 });
s.addNotes(t(16, "notas"));

// ---------- 13. quanto reservar ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(17, "text1"), { placeholder: "title" });
imagem(s, "g_regras.png", { x: 0.5, y: 1.15, w: 5.6, razao: 1.4177,
  alt: "Curva da reserva fixa de 25 a 95% e pontos da reserva por demanda cooperativa (3,3; 8,8) e individual (0,5; 1,3)" });
destaque(s, { x: 6.5, y: 1.3, w: 3.0, valor: t(17, "text2"), rotulo: t(17, "text3"), cor: C.accent2 });
texto(s, t(17, "text4"),
  { x: 6.5, y: 3.0, w: 3.0, h: 2.0, fontSize: 13, color: C.text2 });
s.addNotes(t(17, "notas"));

// ---------- 13b. regras por cenário ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(18, "text1"), { placeholder: "title" });
imagem(s, "g_regras_cenarios.png", { x: 0.8, y: 0.95, w: 8.4, razao: 2.25,
  alt: "Um painel por cenário com a curva da reserva fixa e os pontos da reserva por demanda cooperativa e individual; o ganho cooperativo varia de 2,7 pp no cenário 3 a 19,4 pp no cenário 4" });
texto(s, "",
  { x: 0.5, y: 4.75, w: 9.0, h: 0.6, fontSize: 13, color: C.text2, align: "center" });
s.addNotes(t(18, "notas"));

// ---------- 13c. carga de fundo ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(19, "text1"), { placeholder: "title" });
imagem(s, "g_carga.png", { x: 0.4, y: 1.1, w: 5.6, razao: 1.4177,
  alt: "Ganho na fração migrada por carga de fundo: os 5 em grupo, 3,9; 6,5 e 8,8 pp com 78, 117 e 156 Erlangs; os 5, cada um sozinho, 0,4; 0,9 e 1,3 pp" });
destaque(s, { x: 6.3, y: 1.3, w: 3.2, valor: t(19, "text2"), rotulo: t(19, "text3"), cor: C.accent2, tam: 30, h: 0.6 });
destaque(s, { x: 6.3, y: 2.75, w: 3.2, valor: t(19, "text4"), rotulo: t(19, "text5"), tam: 30, h: 0.6 });
texto(s, t(19, "text6"),
  { x: 6.3, y: 4.05, w: 3.2, h: 1.0, fontSize: 13, color: C.text2 });
s.addNotes(t(19, "notas"));

// ---------- 14. aviso compartilhado ----------
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Resultados" });
s.addText(t(20, "text1"), { placeholder: "title" });
imagem(s, "g_aviso_quem.png", { x: 0.4, y: 1.1, w: 5.6, razao: 1.4177,
  alt: "Ganho contra a referência sem aviso e sem cooperação. Rede inteira: só aviso 4,6, só cooperação 8,8, aviso mais cooperação 12,9 pp. Primeiro a descobrir: −3,8; 13,4; 11,5. Os outros: 6,7; 7,6; 13,2" });
destaque(s, { x: 6.3, y: 1.15, w: 3.2, valor: t(20, "text2"), rotulo: t(20, "text3"), cor: C.accent2, tam: 32, h: 0.65 });
destaque(s, { x: 6.3, y: 2.6, w: 3.2, valor: t(20, "text4"), rotulo: t(20, "text5"), cor: C.accent3, tam: 32, h: 0.65 });
texto(s, t(20, "text6"),
  { x: 6.3, y: 4.2, w: 3.2, h: 1.0, fontSize: 13, color: C.text2 });
s.addNotes(t(20, "notas"));

// ---------- 15. limitações ----------
pres.addSection({ title: "Encerramento" });
s = pres.addSlide({ masterName: "CONTEUDO", sectionTitle: "Encerramento" });
s.addText(t(21, "text1"), { placeholder: "title" });
cartao(s, { x: 0.5, y: 1.15, w: 4.4, h: 1.25, n: 1, titulo: t(21, "text2"), corpo: t(21, "text4"), cor: C.accent3 });
cartao(s, { x: 5.1, y: 1.15, w: 4.4, h: 1.25, n: 2, titulo: t(21, "text3"), corpo: t(21, "text5") });
cartao(s, { x: 0.5, y: 2.55, w: 4.4, h: 1.25, n: 3, titulo: t(21, "text6"), corpo: t(21, "text8") });
cartao(s, { x: 5.1, y: 2.55, w: 4.4, h: 1.25, n: 4, titulo: t(21, "text7"), corpo: t(21, "text9") });
cartao(s, { x: 0.5, y: 3.95, w: 9.0, h: 1.2, n: 5, titulo: t(21, "text10"),
  corpo: t(21, "text11") });
s.addNotes(t(21, "notas"));

// ---------- 16. conclusão ----------
s = pres.addSlide({ masterName: "ESCURO", sectionTitle: "Encerramento" });
s.addText(t(22, "text1"), { placeholder: "title" });
const conclusoes = [
  [t(22, "text2"), C.accent2],
  [t(22, "text3"), C.accent1],
  [t(22, "text4"), C.accent3],
];
conclusoes.forEach(([t, cor], i) => {
  const y = 1.45 + i * 0.95;
  s.addShape(pres.shapes.OVAL, { x: 0.5, y: y + 0.17, w: 0.36, h: 0.36, fill: { color: cor }, line: { type: "none" },
    objectName: `conclusao_circulo_${i + 1}` });
  texto(s, t, { x: 1.1, y, w: 8.4, h: 0.7, fontSize: 16, color: C.background1, valign: "middle" });
});
texto(s, "", { x: 0.5, y: 4.65, w: 9.0, h: 0.5, fontSize: 20, bold: true, color: C.accent1 });
s.addNotes(t(22, "notas"));

// ---------- escrever ----------
(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
