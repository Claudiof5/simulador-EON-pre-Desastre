# Roteiro da apresentação (bottom-up, 20 min; máximo 25)

## A história em um parágrafo

Começamos do básico: como uma rede óptica elástica divide o espectro em slots e como uma requisição ganha um caminho e um bloco de slots. Depois mostramos quem usa essa rede: um provedor de infraestrutura e vários provedores de nuvem, cada um com sua overlay, num exemplo real dos nossos cenários. Aí chega o desastre previsto: na janela de aviso, cada provedor precisa tirar seus dados críticos do nó ameaçado, disputando espectro com o tráfego de fundo e com os outros provedores. A partir daí a solução é construída em três tentativas:
1. desviar o tráfego do desastre, que ajuda e vira a referência;
2. reservar espectro sozinho, que ajuda pouco, porque só vale nos enlaces que o provedor usa sozinho;
3. reservar em grupo, trocando só informação, que libera muito mais enlaces e dá o maior ganho.

Fechamos com o que importa e o que não importa (quanto reservar pesa pouco), com o aviso compartilhado e com as limitações.

**Fio condutor:** "o espectro que eu libero só fica para mim se ninguém de fora usa o enlace".

---

## Slides (22 slides)

| # | Slide | Mensagem | Visual | Tempo |
|---|---|---|---|---|
| 1 | Capa | tema e roteiro (do básico à solução) | — | 0:20 |
| 2 | Como uma rede óptica elástica aloca espectro | slots, contiguidade, continuidade, First-Fit, bloqueio; modulação (sem números da simulação) | `alocacao.png` | 1:15 |
| 3 | Desastres na literatura | antes / janela de aviso / depois; reserva de espectro é comum, mas com vários inquilinos o espectro liberado é ocupado por outro (multiplexação estatística) | cartões | 1:30 |
| 4 | Um dono da rede, vários provedores de nuvem | InP + provedores; visão local; sem controle central; espectro dividido | `sistema.png` | 1:00 |
| 5 | A rede física: USNET | 24 nós, 43 enlaces, 250–2600 km; desastre no nó 9 | `topologia.png` | 0:45 |
| 6 | Exemplo: 5 provedores sobre a USNET | overlays reais de um cenário; 12 enlaces com σ = 1; saídas do nó 9 com 4–5 usuários | `provedores.png` | 0:50 |
| 7 | Um desastre previsto: corrida contra o tempo | janela de aviso, descoberta em tempos diferentes, disputa pelo espectro; pergunta | `linha_tempo.png` | 1:00 |
| 8 | Tentativa 1: desviar do desastre | +7,7 pp; vira a referência | `g_referencia.png` | 0:45 |
| 9 | Tentativa 2: reservar sozinho | retoma o slide 3: espaço liberado é tomado por quem está fora; só σ = 1; +1,3 pp | cartões | 0:40 |
| 10 | Tentativa 3: reservar em grupo (proposta) | onde reservar: σ(e) → enlaces exclusivos; cada membro restringe só o próprio tráfego | `mecanismo_a.png` | 1:00 |
| 11 | Primeira ideia: reserva fixa | ρ% fixo de cada enlace exclusivo (25–95%); pequeno: atrasado não termina; grande: prende espectro à toa | faixa de slots + cartões | 0:40 |
| 12 | Refinamento: reserva adaptativa por demanda | regra (pendente ÷ tempo × capacidade); cresce se atrasa, encolhe se adianta, some ao terminar; maior pedido no enlace | fórmula | 1:30 |
| 13 | Como avaliamos: cenários e métricas | 5 provedores, 10 cenários, 32 grupos, 3 cargas, 1.290 simulações; fração migrada η, bloqueio do fundo, comparação pareada (pp, IC 95%) | números + cartões | 1:00 |
| 14 | O ganho cresce com o grupo | +8,8 pp com os 5 contra +1,3 pp cada um sozinho; custo +3,3 pp | `g_ganho_k.png` | 1:00 |
| 15 | Para cada provedor, entrar compensa | ganho ao entrar 1,5 → 9,1 pp; piora em só 6% dos casos (pior −3,9 pp) | `g_adesao.png` | 1:00 |
| 16 | Por quê: mais enlaces para reservar | 8,5 em grupo × 2,2 sozinhos; mesma eficiência por ponto de bloqueio | `g_enlaces.png` | 1:30 |
| 17 | Quanto reservar importa menos que onde | +0,9 pp da regra por demanda ao mesmo custo | `g_regras.png` | 1:00 |
| 18 | Cenário a cenário: por que o intervalo é largo | ganho de 2,7 a 19,4 pp entre cenários; ordem se repete (pareado) | `g_regras_cenarios.png` | 0:20 |
| 19 | Com menos tráfego de fundo, o ganho cai | grupo 3,9 / 6,5 / 8,8 pp em 78 / 117 / 156 Erlangs; referência 79% → 67%; custo ≈ 3 pp | `g_carga.png` | 0:40 |
| 20 | Avisar os outros soma ao ganho do grupo | mesma referência: rede 4,6 / 8,8 / 12,9; primeiro a descobrir perde 1,9 ao avisar já cooperando (3,8 sem); reciprocidade | `g_aviso_quem.png` | 1:15 |
| 21 | Limitações | nó 9, informação verdadeira, carga alta, caminho principal, quem fica de fora não reserva | cartões | 0:45 |
| 22 | Conclusões | três mensagens; perguntas | — | 0:45 |
| | **Total** | | | **≈ 20 min 30 s** |

As falas de cada slide estão nas notas do apresentador do `.pptx`.
