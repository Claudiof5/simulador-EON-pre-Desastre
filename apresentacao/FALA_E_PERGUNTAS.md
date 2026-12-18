# Apresentação do TCC: estrutura, fala e perguntas da banca

Duração: 20 min recomendados (máximo 25) · fala atual ≈ 20 min 30 s · 22 slides · arquivo: `TCC_apresentacao.pptx`

Fio condutor (repita quando puder): **"o espectro que eu libero só fica para mim se ninguém de fora usa o enlace".**

---

## Parte 1: Fala

Em cada slide, a fala em tópicos, na ordem, na primeira pessoa. Os trechos entre colchetes são o que dá para cortar se o tempo apertar.

### Abertura

#### Slide 1. Capa (≈ 20 s)
- Bom dia. Meu nome é … e vou apresentar meu TCC: **Reserva cooperativa de espectro para migração de datacenters na janela de aviso**.
- O cenário: uma rede óptica elástica compartilhada por **vários provedores de nuvem**, que precisam ajustar como alocam seus recursos para **priorizar a migração antes de um desastre**.
- Vou partir de como a rede aloca espectro e construir a solução passo a passo.

### Fundamentos

#### Slide 2. Como uma rede óptica elástica aloca espectro (≈ 1 min 15 s)
- Modelo a rede como um **grafo**: os nós são os pontos da rede e as **arestas são os enlaces de fibra**.
- O espectro de cada fibra é dividido em **slots de frequência**, fatias que podem ser usadas de forma independente.
- Uma **requisição** pede uma conexão de um nó a outro: aqui, de **A até D**.
- Para atendê-la, a rede escolhe um **caminho** (A–B–C–D, em verde) e um **bloco de slots** nesse caminho. Isso é o lightpath.
- O bloco precisa respeitar duas regras:
  - **contiguidade:** os slots são vizinhos dentro de cada enlace, sem buracos;
  - **continuidade:** são os mesmos índices em todos os enlaces do caminho, porque o sinal não muda de frequência no meio do caminho.
- Na figura, as cores mostram o que daria errado **sem cada regra**:
  - **âmbar, sem continuidade:** cada enlace tem 3 slots vizinhos livres (A–B 3 a 5, B–C e C–D 6 a 8), mas em posições diferentes;
  - **vermelho, sem contiguidade:** os 3 primeiros livres de cada enlace, nem vizinhos nem alinhados;
  - **verde:** o primeiro bloco que serve nos três enlaces, o **9 a 11**.
- **First-Fit**, o método que vou usar, é o mais básico: tenta os caminhos candidatos em ordem (o tracejado é outro candidato) e pega o **primeiro bloco livre**.
- Se não há bloco em nenhum caminho, a requisição é **bloqueada**.
- [Caminhos mais curtos permitem modulações mais eficientes, que gastam menos slots.]

#### Slide 3. Desastres na literatura: antes, durante o aviso, depois (≈ 1 min 30 s)
- A literatura divide as ações contra desastres em **três momentos** (Rak et al., 2021):
  - **antes, proativa:** a rede se prepara para falhas futuras, por exemplo com caminhos de backup (Shen et al., 2016);
  - **na janela de aviso:** entre o alerta e a falha, a preparação: evacuar dados (Ferdousi et al., 2015; Ma et al., 2017), reconfigurar a rede (Tornatore et al., 2020). **É aqui que este trabalho está**;
  - **depois, reativa:** restaurar o tráfego, como a família **DRAMA** (Zou et al.) e o trabalho de **Sahoo et al.**
- Simplificando muito, todos tratam de **como priorizar um tráfego em detrimento de outro**.
  - A DRAMA, por exemplo, cria uma **zona de mitigação** onde o tráfego não prioritário recebe serviço degradado.
- Uma estratégia que se repete é a **reserva de espectro** (*trunk reservation*; Callegati et al., 2014; Bonani et al., 2018): numa fibra, uma faixa dos slots fica exclusiva para um tipo de tráfego.
- E o que vamos trazer de novo? (transição para o próximo slide)

**Referências do slide 3** (todas estão no artigo; para consulta e perguntas):

| Fase / ideia | Trabalho | O que faz |
|---|---|---|
| Classificação das fases | **Rak et al. (2021)** | survey de resiliência a desastres em redes ópticas; separa ações proativas, de preparação (entre o alerta e o desastre) e reativas |
| Antes: proteção | **Shen, Guo e Bose (2016)** | survey de redes ópticas elásticas sobreviventes: proteção com caminhos de backup dedicados ou compartilhados, pensada para falhas isoladas |
| Janela de aviso: evacuação | **Ferdousi et al. (2015)** | evacuação rápida de dados de datacenters ameaçados em redes ópticas de nuvem |
| Janela de aviso: backup | **Ma et al. (2017)** | backup de dados com aviso antecipado entre datacenters interligados por rede óptica |
| Janela de aviso: reconfiguração | **Tornatore et al. (2020)** | reconfiguração da rede e evacuação de dados disparadas pelo alerta |
| Janela de aviso: máquinas virtuais | **Ayoub et al. (2021)** | evacuação online de máquinas virtuais entre datacenters |
| Depois: priorização na restauração | **Família DRAMA, Zou et al. (2021, 2022, 2025)** | define uma zona de mitigação em volta da área atingida; só o tráfego dessa zona pode ser reconfigurado, com serviço degradado, para dar lugar ao tráfego atingido pelo desastre |
| Depois: cooperação entre domínios | **Sahoo et al. (GLOBECOM 2022; JOCN 2025)** | restauração de serviços de datacenter por meio de um mediador neutro (Provider Neutral Exchange), que equilibra recursos entre provedores de datacenter e operadoras sem expor a topologia delas |
| Reserva de espectro | **Callegati et al. (2014)** | *trunk reservation* em redes ópticas flexíveis, para equilibrar o bloqueio entre conexões de tamanhos diferentes |
| Reserva de espectro | **Bonani et al. (2018)** | classes de serviço definidas por *soft trunk reservation* em redes ópticas elásticas |
| Vários inquilinos | **Kaeval et al. (2022)** | espectro óptico como serviço: cada inquilino recebe a sua própria fatia do espectro, enquanto no nosso modelo o espectro de um enlace é compartilhado |

### Cenário

#### Slide 4. Um dono da rede, vários provedores de nuvem (≈ 1 min)
- Na literatura, o problema quase sempre é resolvido de forma **centralizada**: um operador decide tudo, ou um **mediador** garante a estratégia.
- Aqui o cenário é outro:
  - um **provedor de infraestrutura (InP)** é dono das fibras;
  - vários **provedores de nuvem** alugam redes virtuais, as **overlays**, sobre ela;
  - cada provedor **vê só a própria overlay** e aloca o próprio tráfego;
  - eles só podem se coordenar **trocando informação e combinando estratégias**;
  - **nem todos aceitam participar**, e cada um **descobre o desastre num momento diferente**.
- No pré-desastre, cada provedor quer migrar seus dados para o nó **mais distante** do desastre.
- Com a infraestrutura compartilhada, a reserva de espectro fica mais difícil:
  - se eu reservo parte de um enlace que **outros provedores também usam**, o espaço que eu libero pode ser **ocupado pelo tráfego deles**;
  - **"o espectro que eu libero só fica para mim se ninguém de fora usa o enlace".**
- Notação: **σ(e)** = número de provedores que usam o enlace e.

#### Slide 5. A rede física: USNET (≈ 45 s)
- A rede de todas as simulações é a **USNET**: 24 nós, 43 enlaces, com as distâncias reais entre os nós.
- O desastre está fixo no **nó 9**, com os **5 enlaces que saem dele**.
- Escolhi esse nó por uma análise de **corte mínimo balanceado**: ele separa a rede em dois grupos grandes de nós e cria um **gargalo**, o que estressa a rede.

#### Slide 6. Exemplo: 5 provedores sobre a USNET (≈ 50 s)
- Um exemplo real de cenário: a overlay de cada provedor e o **destino da migração** de cada um (círculo verde), o nó mais distante do desastre na overlay dele.
- O último painel é um mapa de calor de **quantos provedores usam cada enlace**, o σ(e).
- 12 enlaces são usados por **um provedor só**.
- Mas **os enlaces que saem do nó 9**, por onde toda migração passa, são usados por **4 ou 5 provedores**.
- **"Guardem isso"**: é o que vai explicar os resultados (slide 16).

### Problema

#### Slide 7. Um desastre previsto: corrida contra o tempo (≈ 1 min)
- Entre o alerta e a falha existe a **janela de aviso**, de cerca de **5 minutos**.
- Cada provedor descobre a ameaça **num momento diferente**; quem descobre tarde tem pouco tempo.
- Nessa janela, cada um precisa tirar os **dados críticos** do nó 9.
- Ele disputa espectro com o **tráfego normal**, que continua, e com a **migração dos outros**.
- **A pergunta do trabalho:** dá para migrar mais antes da falha **só trocando informação**, sem ninguém controlar a rede?
- Vou responder em três tentativas, uma construída sobre a outra.

### Construindo a solução

#### Slide 8. Tentativa 1: desviar do desastre (≈ 45 s)
- Antes de tudo, criei uma estratégia simples para servir de **referência** nas comparações: o roteamento **ciente do desastre**.
- Assim que um provedor descobre a ameaça, o tráfego que **não começa nem termina no nó 9** passa a usar **só caminhos que evitam** o nó 9.
- A migração, que sai do nó 9, continua podendo usar qualquer caminho.
- Só isso já aumenta a fração migrada média em **7,7 pontos percentuais**, de 59% para 67%, nos 10 cenários.
- Cada provedor faz isso sozinho; essa é a **referência** de agora em diante.

#### Slide 9. Tentativa 2: reservar espectro sozinho (≈ 40 s)
- Segunda ideia: usar a **reserva de espectro** que vimos na literatura.
- Supondo que o InP divulgue **quantos provedores usam cada enlace**, um provedor sabe quais enlaces **só ele usa** (σ = 1).
- Nesses enlaces, se estão no **caminho principal da migração**, ele reserva espectro: o próprio tráfego de fundo fica fora da faixa reservada.
- Resultado: **+1,3 ponto** sobre a referência, mesmo com os cinco fazendo isso.
- O problema: as overlays **se cruzam muito**, e os enlaces exclusivos ficam longe do nó 9.

#### Slide 10. Tentativa 3: reservar em grupo (a proposta) (≈ 1 min)
- A estratégia principal do trabalho é a **reserva em grupo**.
- O grupo cooperante é um **acordo feito de antemão** entre provedores; cada membro começa a reservar quando descobre a ameaça.
- O InP divulga **quantos** provedores usam cada enlace, **sem dizer quais**.
- Se esse número é igual ao número de membros do grupo que usam o enlace, **só membros usam aquele enlace**: ali, reservar funciona.
- No exemplo, com A, B e C compartilhando enlaces e o grupo formado por **A e B**:
  - os enlaces **w–u** e **u–d_A** podem ser reservados;
  - o enlace de saída **s–w** não, porque C também o usa.
- Cada membro restringe **só o próprio tráfego**; não há controlador central.
- Transição: "isso responde **onde** reservar. Agora, **quanto**."

#### Slide 11. Primeira ideia: reserva fixa (≈ 40 s)
- A primeira variação é a **reserva fixa**: uma porcentagem ρ dos slots de cada enlace reservável, escolhida antes, mantida até a falha.
- Testei de **25% a 95%**.
- O problema é escolher ρ antes:
  - pequeno demais, quem está atrasado não termina;
  - grande demais, prende espectro à toa e bloqueia o tráfego normal.

#### Slide 12. Refinamento: reserva adaptativa por demanda (≈ 1 min 30 s)
- A segunda, mais elaborada, usa **o volume que ainda falta migrar** e **o tempo até a falha** para calcular o **throughput necessário** para terminar a tempo.
- Lendo a fórmula: o que falta migrar, dividido pelo tempo que resta e pela capacidade de um slot, dá os **slots que o membro precisa agora**.
- Ela é recalculada a cada instante, então a reserva:
  - **cresce** quando o provedor está atrasado, até o enlace inteiro perto da falha;
  - **encolhe** quando está adiantado;
  - **some** quando ele termina os dados críticos.
- Num enlace com vários membros, vale o **maior pedido**, limitado ao tamanho do enlace.
- [Exemplo: A pede 40 slots e B pede 70 no mesmo enlace: a reserva é 70.]

#### Slide 13. Como avaliamos: cenários e métricas (≈ 1 min)
- Criei **10 cenários aleatórios**, todos com **5 provedores** sobre a USNET e desastre no nó 9.
- Em cada cenário, testei **todos os 32 grupos possíveis** (todas as combinações dos 5 provedores).
- Cada provedor descobre o desastre num tempo independente.
- Também variei a **carga de fundo**, em três níveis, para ver se o resultado vale com a rede menos carregada.
- No total, **1.290 simulações**.
- Duas métricas:
  - **fração migrada (η):** a parte dos dados críticos que sai antes da falha; η = 1 é migração completa;
  - **bloqueio do fundo:** a fração do tráfego normal recusada, o **custo** de reservar.
- Sempre comparo com a **referência no mesmo cenário** e dou o ganho em **pontos percentuais**, com intervalo de confiança de 95%.

#### Slide 14. O ganho cresce com o tamanho do grupo (≈ 1 min)
- Este é o ganho na fração migrada pelo **número de provedores no grupo**, contra a referência.
- Quanto mais membros, maior o ganho, e ele **dispara no fim**: com os cinco, chega a **8,8 pontos percentuais**, positivo nos 10 cenários.
- O ponto amarelo é a **reserva individual**, os mesmos cinco cada um reservando sozinho: **1,3 ponto**.
- O custo é cerca de **3 pontos** a mais de bloqueio do próprio tráfego de fundo.
- Transição: "isso é para a rede. E para cada provedor, vale entrar?"

#### Slide 15. Para cada provedor, entrar no grupo compensa (≈ 1 min)
- Aqui olho para **um provedor**: quanto ele ganha ao entrar num grupo, comparado com o **mesmo grupo formado sem ele**.
  - Ex.: um grupo de 3 já existe; quanto o quarto ganha ao entrar?
- Verde: o ganho na **própria migração**. Cinza: o aumento do bloqueio do **próprio tráfego de fundo**.
- **Em média**, entrar compensa em qualquer tamanho de grupo, e mais quanto mais membros já existem: de **1,5** a **9,1 pontos**.
- Só em **6% dos casos** entrar piora a própria migração, e a pior perda foi de **3,9 pontos**.

#### Slide 16. Por quê: o grupo libera mais enlaces (≈ 1 min 30 s)
- Calculei a média de **enlaces reservados** por tamanho do grupo, e quantos a reserva individual consegue.
- Com os cinco: **8,5 enlaces em grupo**, contra **2,2** cada um sozinho.
- Por quê? Lembram do mapa de calor: os enlaces que saem do nó 9 têm **4 ou 5 provedores**. Eles só viram reserváveis com **quase todos no grupo**, e por isso o ganho dispara no fim.
- Ponto importante: **por ponto de bloqueio**, reservar sozinho ou em grupo compra a **mesma migração**. A diferença é que o grupo tem **muito mais onde reservar**.

#### Slide 17. Quanto reservar importa menos que onde (≈ 1 min)
- Volto à comparação entre a **reserva fixa** e a **por demanda**.
- Eixo x: aumento do bloqueio de fundo; eixo y: ganho na fração migrada.
- A curva cinza são os valores de ρ; o ponto verde é a por demanda em grupo; o amarelo, a por demanda individual.
- **Ao mesmo custo**, a por demanda migra só **0,9 ponto a mais** que a fixa. As duas ficam quase na **mesma curva**.
- Ou seja: a regra de quanto reservar pesa pouco; o que pesa é **onde** se pode reservar.

#### Slide 18. Cenário a cenário: por que o intervalo é largo (≈ 20 s)
- O intervalo de confiança é largo porque os **cenários são muito diferentes**: onde cada provedor está, quando descobre, quanto tem para migrar.
- O ganho em grupo vai de **2,7** a **19,4 pontos** conforme o cenário.
- Mas, dentro de cada cenário, a ordem se repete: a por demanda em grupo fica acima da individual em todos e acima da curva fixa em 9 de 10. Por isso as comparações são **pareadas**.

#### Slide 19. Com menos tráfego de fundo, o ganho cai (≈ 40 s)
- Repeti o grupo de 5, em grupo e individual, com **três cargas de fundo**: 156 Erlangs (a carga até aqui), 117 e 78.
- O ganho em grupo cai de **8,8** para **6,5** e **3,9 pontos**, mas continua positivo e sempre acima da reserva individual.
- Faz sentido: com menos carga, a referência já migra mais (67% → 79%), e uma rede onde é mais fácil alocar precisa menos de reserva.
- O custo fica em cerca de **3 pontos** nas três cargas.

#### Slide 20. Avisar os outros soma ao ganho do grupo (≈ 1 min 15 s)
- Até aqui, cada provedor descobria sozinho. E se o **primeiro a descobrir simplesmente avisar os outros**?
- Três situações, todas contra a mesma referência: **só o aviso**, **só a cooperação** e **aviso + cooperação**.
- **Só o aviso:** a rede ganha **4,6 pontos**, mas o primeiro **perde 3,8**. Ele tinha a vantagem de migrar com a rede mais leve, e avisar tira essa vantagem.
- **Só a cooperação:** o primeiro é quem mais ganha (13,4), porque começa a reservar antes.
- **Aviso + cooperação:** a rede ganha **12,9 pontos**, e os provedores que completam a migração passam de **16% para 38%**.
  - O primeiro ainda ganha 11,5 contra a referência, mas **1,9 a menos** do que ganharia sem avisar.
- A dinâmica: avisar beneficia o grupo, mas não quem avisa, **dentro do mesmo desastre**.
- Ao longo de vários desastres, sem saber se vai ser o primeiro, **avisar compensa em média**, desde que os outros façam o mesmo.

### Encerramento

#### Slide 21. Limitações (≈ 45 s)
- Fixei o desastre no **nó 9**, para comparar os cenários e garantir provedores com interseção.
- A **previsão é perfeita**, e o InP e os provedores dizem a verdade.
- A rede está **propositalmente carregada**: a migração é cerca de **um terço das requisições** na janela.
- A reserva é feita **só no caminho principal**.
- Nos grupos parciais, **quem fica de fora não reserva**: usa só o roteamento ciente do desastre. Usar a reserva individual para eles seria uma comparação mais justa. Com os cinco no grupo, nada muda.

#### Slide 22. Conclusões (≈ 45 s)
- Só trocando informação, os provedores migram **até 8,8 pontos percentuais a mais** que a referência.
- O ganho vem de conseguir reservar **mais enlaces** quanto mais membros cooperam; por isso é bom que **quase todos** participem.
- Avisar os outros do desastre aumenta o ganho de todos, mas **não beneficia diretamente quem avisa**; depende de reciprocidade.
- **"Obrigado. Fico à disposição para perguntas."**

---

## Parte 2: Perguntas prováveis da banca

### Sobre o modelo e as premissas

**1. Por que o desastre é sempre no nó 9? Os resultados valem para outros locais?**
O nó 9 foi escolhido por uma análise de corte mínimo balanceado, para estressar a rede: é central e sua falha corta ligações importantes. Fixar o local deixa os cenários comparáveis, mas prende o resultado a esse local. O efeito depende de quantos enlaces podem ser reservados, sobretudo os de saída do nó atingido. Num local com enlaces de saída menos compartilhados, esperamos que reservar sozinho ajude mais e que a vantagem da cooperação diminua, mas não testamos. O gerador de cenários já sorteia o nó de desastre; é o trabalho futuro mais direto.

**2. O InP aceitaria divulgar σ(e)? Isso não expõe informação sensível?**
Divulgar só a contagem, sem nomes, é uma premissa do trabalho. Ela é plausível porque o InP já tem essa informação e existem precedentes de divulgação abstrata (frameworks como o ACTN, coleta de SRLG). Mas não é anônimo: num grupo com 4 de 5 provedores, os membros deduzem a overlay do quinto. A alternativa é o InP responder só "este enlace é usado apenas por membros?", com um bit por enlace, o que leva aos mesmos enlaces e aos mesmos resultados.

**3. E se um provedor mentir ou não restringir o próprio tráfego?**
O modelo assume que todos dizem a verdade e cumprem a restrição. Um membro que não restringe ocuparia o espaço reservado para os outros, e o ganho cairia. Na prática seria preciso monitorar o cumprimento, o que é viável para o InP, ou contar com acordos entre os provedores. Fica como trabalho futuro.

**4. A previsão perfeita não é irreal?**
É uma simplificação: o provedor sabe exatamente onde e quando a falha ocorre. Com incerteza, seria preciso migrar com margem, o que favoreceria começar cedo. Isso reforça o valor do aviso compartilhado.

**5. Por que a migração são muitas requisições curtas de 1 s, e não um fluxo longo?**
Modelamos a migração como muitas conexões curtas, com a mesma distribuição de taxa e duração do tráfego normal. Isso permite que ela aproveite o espectro que vai se liberando. Um fluxo longo e contínuo seria outro modelo, mais difícil de encaixar numa rede congestionada; não fizemos essa variação.

**6. O provedor que termina a migração continua migrando?**
Sim. D_i é o volume de dados críticos. Depois dele, o provedor continua evacuando dados de menor prioridade, no mesmo ritmo, até a falha, e só os críticos contam na fração migrada. Se ele parasse, sobraria mais espectro para os outros.

**7. Por que contar bloqueio por requisição e não por banda?**
É a métrica usual e a mais simples. Como requisições grandes são mais difíceis de encaixar, contar requisições provavelmente subestima a banda perdida. A métrica principal, a fração migrada, é em volume e não sofre com isso.

**8. Por que First-Fit e não outro algoritmo de alocação?**
First-Fit é a referência clássica em redes elásticas e é simples. O mecanismo proposto não depende do algoritmo: ele só retira slots do que o tráfego de fundo pode usar. Com outro algoritmo os números mudariam, mas a lógica de "onde pode reservar" continua a mesma.

**9. Por que 3 caminhos antes do aviso e 10 depois?**
Em operação normal os provedores usam poucos caminhos. Durante o aviso, precisam de mais alternativas para desviar do nó 9 e de enlaces congestionados. A mesma regra vale para todas as variantes, inclusive o First-Fit de comparação, então a comparação é justa.

**10. A modulação não é simplificada demais?**
Sim. Os quatro níveis por distância são um modelo simplificado de alcance. Ele captura o efeito principal, caminhos longos gastando mais slots, sem modelar a camada física em detalhe.

### Sobre o mecanismo

**11. Qual a diferença para a trunk reservation clássica?**
A técnica de reservar é a mesma. A novidade é onde a reserva é legítima (só em enlaces que o grupo prova exclusivos) e quem a impõe (cada provedor sobre o próprio tráfego, sem controlador central). A trunk reservation clássica é aplicada por um único operador sobre toda a rede.

**12. Por que não usar preempção ou um controlador central que priorize a migração?**
O cenário é de provedores independentes que não cedem o controle da própria alocação a ninguém. A pergunta do trabalho é justamente quanto dá para ganhar só trocando informação. Um controlador central seria o limite superior; não o calculamos, e isso está nas limitações.

**13. Por que a reserva por demanda, se a fixa com ρ = 95% migra mais?**
A fixa com ρ = 95% migra mais porque reserva mais e custa mais: 5,6 pp de bloqueio do fundo, contra 3,3. No mesmo custo, a por demanda fica 0,9 pp acima. As vantagens dela são não exigir escolher ρ de antemão e liberar o espectro quando o membro termina. A fixa, por sua vez, não exige trocar volumes pendentes.

**14. Por que a reserva é só no caminho principal?**
Para manter o mecanismo simples e a comparação justa entre as regras. Reservar também nos caminhos alternativos aumentaria o custo e espalharia a restrição; fica como extensão.

**15. O mecanismo escala para muitos provedores?**
O mecanismo, sim: cada provedor só compara contagens por enlace. O que não escala é avaliar todos os grupos possíveis (2^I subconjuntos), mas isso é só da avaliação experimental.

### Sobre os resultados e a estatística

**16. Dez cenários bastam? Os resultados são significativos?**
O ganho principal (+8,8 pp) tem IC de 5,3 a 12,3 e é positivo nos 10 cenários. O roteamento ciente do desastre também é positivo nos 10. Comparar no mesmo cenário (pareado) remove a variação entre cenários, que é grande. Resultados pequenos, como o +0,9 pp da regra por demanda, têm IC estreito, mas acima de zero.

**17. As barras do slide 7 se sobrepõem. A diferença não é significativa?**
As barras mostram a média de cada variante, e os cenários variam muito entre si. A comparação certa é pareada, no mesmo cenário: ali o ganho é +7,7 pp, com IC de 5,5 a 9,9, positivo em todos os 10.

**18. Por que o ganho só aparece com quase todos no grupo?**
Porque os enlaces de saída do nó 9, por onde toda migração passa, são usados por 4 ou 5 provedores. Eles só podem ser reservados quando todos os seus usuários estão no grupo. Com quatro membros, o grupo reserva 4,1 enlaces em média; com cinco, 8,5.

**19. Se a eficiência por ponto de bloqueio é a mesma, qual a vantagem de cooperar?**
Sozinho, cada provedor tem pouco onde reservar e para em 1,3 pp. O grupo tem muito mais enlaces disponíveis e pode ir até 8,8 pp. A cooperação não torna a reserva mais eficiente; ela aumenta o quanto se pode reservar.

**20. Vale a pena para um provedor entrar no grupo?**
Em média sim, em qualquer tamanho de grupo, e mais quanto mais completo ele estiver. Entrar piora a própria migração em só 6% dos casos, no máximo 3,9 pp. O custo é cerca de 1 pp de bloqueio do próprio fundo a cada 3 pp de migração.

**21. Quem fica de fora do grupo é prejudicado?**
Em média, pouco: perde no máximo 0,3 pp de migração. Em subconjuntos específicos pode perder até 6,4 pp, porque a migração extra dos membros ocupa enlaces compartilhados. E nos grupos parciais quem fica de fora não reserva, o que é uma limitação do desenho experimental.

**22. Os resultados valem para redes pouco carregadas?**
Não necessariamente. Mesmo com metade do tráfego de fundo a rede continua bem carregada, com bloqueio da migração entre 50% e 65% na referência. Com menos carga, o ganho cai de 8,8 para 3,9 pp. Em redes leves, a migração quase não disputa espectro e a reserva ajudaria pouco.

**23. Por que só 38% completam a migração mesmo no melhor caso?**
O volume de dados é grande para a janela, e as migrações disputam os mesmos enlaces de saída do nó 9. A reserva restringe só o tráfego de fundo e não resolve a disputa entre migrações. Para ir além seriam necessárias outras alavancas, como coordenar as próprias migrações.

**24. Por que quem avisa perde? Avisar compensa?**
O primeiro a descobrir migrava sozinho no começo. Ao avisar, passa a disputar os enlaces de saída com todos desde o início e perde, em média, 3,8 pp (1,9 com a reserva). Para quem não sabe se será o primeiro, avisar compensa em média, desde que haja reciprocidade e que ninguém seja sempre o primeiro. É uma questão de confiança, que não modelamos.

### Sobre o trabalho em geral

**25. Como o simulador foi validado?**
É um simulador de eventos discretos (SimPy e NetworkX) com código público. O tráfego é gerado antes e reproduzido igual em todas as variantes, e a simulação é determinística dado o cenário. A parte compartilhada antes da primeira descoberta foi verificada contra rodadas completas, com resultados idênticos.

**26. Qual a diferença para os trabalhos de Sahoo et al. e da família DRAMA?**
Eles atuam depois da falha. A DRAMA trabalha numa única rede; Sahoo et al. usam um mediador que equilibra recursos entre provedores. Este trabalho atua antes da falha, na janela de aviso, com provedores independentes que só trocam informação, sem nenhum mediador decidindo a alocação.

**27. Disponibilidade aqui é o quê?**
É um menos a taxa de bloqueio, não a disponibilidade clássica de dois terminais. Uso esse termo só nesse sentido.

**28. Quais os próximos passos?**

- sortear o local do desastre e testar desastres regionais;
- fazer quem fica de fora usar a reserva individual;
- calcular o limite com controle central;
- reservar também nos caminhos alternativos;
- coordenar as migrações entre membros;
- testar outras topologias e cargas menores.

---

## Números para ter na ponta da língua

| O quê                                    | Valor                                                     |
| ---------------------------------------- | --------------------------------------------------------- |
| Ganho do roteamento ciente do desastre   | +7,7 pp (59,4% → 67,2%)                                   |
| Ganho com os 5 cooperando                | +8,8 pp (IC 5,3–12,3), custo +3,3 pp de bloqueio do fundo |
| Cada um reservando sozinho               | +1,3 pp (IC 0,0–2,7)                                      |
| Enlaces reservados, os 5                 | 8,5 em grupo × 2,2 sozinhos                               |
| Regra por demanda × fixa, ao mesmo custo | +0,9 pp (IC 0,4–1,5)                                      |
| Aviso compartilhado                      | +4,6 pp; com cooperação +12,9 pp                          |
| Completam a migração                     | 16% (referência) → 38% (aviso + cooperação)               |
| Metade da carga de fundo                 | ganho cai para +3,9 pp                                    |
| Cenários e rodadas                       | 10 cenários, 32 grupos, 3 cargas, 1.290 simulações        |
| Janela de aviso                          | ≈ 5 min (206–372 s)                                       |
| Rede                                     | USNET: 24 nós, 43 enlaces, 200 slots por enlace           |
