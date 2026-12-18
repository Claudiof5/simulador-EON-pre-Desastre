# Comentários do orientador — TCC.pdf

Anotações à mão (em vermelho, em inglês) na versão enviada ao orientador (`TCC.pdf`, 20 páginas).
Citações do orientador entre aspas; páginas referem-se ao PDF anotado.

## Estrutura geral

- [ ] **Introdução (p.1):** seguir a ordem
  1. contexto/cenário;
  2. relevância do problema;
  3. crítica à literatura atual;
  4. lacuna;
  5. nossa proposta.
- [ ] **Organização (p.2):** antes do parágrafo que lista as seções, inserir "The rest of this paper is organized as follows:".
- [ ] **Seção 2:**
  - renomear "Background and related work" para **"Related Work"**;
  - remover a 2.1 (EON): "Too basic for a paper";
  - "Insert a comparison table here" (tabela comparando os trabalhos relacionados).
- [ ] **Subtítulos:** menos subseções. Os subtítulos 2.2–2.6, 5.2–5.6 e 6.1–6.7 foram riscados.
- [ ] **Seção 3:**
  - renomear para **"System Architecture and Problem Formalization"**;
  - nova **3.1 "System model"**; a atual 3.1 passa a ser 3.2.
- [ ] **Seção 5:** renomear "Simulation setup" para **"Illustrative Numerical Examples"**.
- [ ] **Mover:**
  - 2º parágrafo da introdução (p.1) → seção 3.1 ("Move to sec 3.1");
  - 1º parágrafo da p.2 → seção 3.1 ("Here you're defining the problem… sec 3.1!");
  - Métricas (3.6) → seção 5 ("Move to sec 5");
  - Tabela 1 → fim da seção 5, logo antes dos resultados ("Put it at the end, right before the results").

## Introdução (p.1–2)

- [ ] "on that window": "Which one?"
- [ ] Várias operadoras compartilhando a infraestrutura: "Why is this important? Relevant?"
- [ ] "Each provider": "Define: (A) infra provider, (B) cloud provider".
- [ ] "neither line of work": "Where is the other line?"
- [ ] Reescrever "cooperate only by exchanging information" como "act together only through information exchange", e "act alone".
- [ ] Acima de "allocator" parece estar escrito "controller" (sugestão de termo).
- [ ] A frase da referência ("The second baseline, the reference, is…") foi circulada, sem comentário.

## Seção 3 — Formulação (p.4–5)

- [ ] "The physical topology is…" → "is **modeled as**…".
- [ ] "most robust modulation format": "Are you considering distance-adaptive modulation?"
- [ ] Definição 1: "Why not in a regular paragraph?"
- [ ] "request r": "Characterize requests".
- [ ] "the same on every link": "Same what?"
- [ ] Parágrafo que explica m(ℓ): "Confusing".
- [ ] "and no link of p failed": riscado; parece sugerir uma forma mais curta.
- [ ] **3.2:**
  - "Fig. describing providers and disaster (V_d)… etc." (figura nova);
  - "the physical infrastructure modeled by G";
  - Definição 2: "Necessary as a 'definition'?"
- [ ] **3.3:** "Why?" perto de "every provider" / "with the others". A marca é ambígua; provavelmente se refere à descoberta independente sem sincronização.
- [ ] **3.3, "starts migrating":** "Migrating what?"
- [ ] **3.3, V_d:** "You could call this 'disaster zone'".

## Seção 4 — Mecanismo (p.6–7)

- [ ] "As noted in the introduction" → "As previously discussed".
- [ ] **Termo "Protection":** "What's protection here?" / "Find another term. Protection is known by another thing."
  Em sobrevivência, *protection* significa caminho de backup. Afeta o nome do mecanismo, o título e o artigo inteiro.
- [ ] **4.2:** "Define first and then use the concept" (protected link é usado antes de ser definido).

## Seção 5 — Simulação (p.8–9)

- [ ] **5.1:** trocar o título por uma frase de abertura: "To assess the performance of the proposed approach, **trace-driven** simulations were carried out using the SimPy library and NetworkX…"
- [ ] **5.1:** "How many runs?"
- [ ] **5.2:** remover "with the link lengths of the topology file in the simulator repository [5]".
- [ ] **5.2, nó de desastre 9 fixo:** "Here's a shortcoming. You should pick it randomly for each set of experiments."
- [ ] **5.2, geração das overlays:** "Say more about it" e "?".

## Resultados (p.14–16)

- [ ] **Fig. 5:** "Too broad…", apontando as barras de erro em ρ = 85% e no cooperativo.
- [ ] **Fig. 6(a):** "Need to explain!", sobre o salto em |K| = 5 e a faixa que se abre.
- [ ] **Fig. 7:** "Confidence interval?" (a figura não mostra IC).

## Sem comentário de conteúdo

- **p.20:** risco acidental nas referências.

## Prioridades

1. **Nó de desastre aleatório.** Único ponto que exige novas simulações e o mais caro: cenários novos, prefixos e todas as variantes.
   Alternativas:
   - rodar um conjunto com outros nós de desastre;
   - tratar como limitação no texto.
2. **Trocar o termo "protection".** Candidatos: "corridor reservation", "cooperative spectrum fencing".
3. **Reestruturar** introdução, trabalhos relacionados (com tabela comparativa) e seções 3 e 5.
4. **Figuras:**
   - operadoras e desastre (3.2);
   - IC na Fig. 7;
   - explicar a Fig. 6(a) e a largura das barras da Fig. 5.
