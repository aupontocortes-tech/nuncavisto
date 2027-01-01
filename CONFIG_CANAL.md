# Configuração do canal Nunca Visto

Não coloque senhas aqui.

## ESTRATÉGIA DE RETENÇÃO (26/12/2026, pedida pelo Thiago) — VALE MAIS que qualquer regra em conflito
Dado do Analytics: o formato novo de 20/12 subiu a retenção média de 40-52% para 54-72%. Melhores: píton-espiã 72% (3.820 views), sangue azul 72%, dorme afundando 68%, come cacto 65%, moscas de avião 61%.
- O FORMATO NOVO DE SHORT (20/12) passa a ser FIXO (o teste acabou).
- TEMA: preferir ANIMAL + reviravolta que envolve GENTE (usado como espião, caçado de um jeito estranho, a ciência depende dele, solto de avião). Se não houver, animal com comportamento extremo. Sem paisagem, lugar ou espaço sem bicho.
- TÍTULO: usar o NOME do bicho e a reviravolta ("O morcego que divide sangue pra salvar a amiga"). PROIBIDO começar com "Esse bicho", "Esse peixe" ou "Essa".
- 1º SEGUNDO: o momento mais impressionante, em movimento e de perto; 1ª frase com até 8 palavras.
- DESCRIÇÃO: 1 pergunta fácil de responder. No vídeo continua sem pergunta no final.
- Vídeo longo continua pausado.

## AJUSTES APROVADOS PELO THIAGO NO APP — VALEM MAIS que qualquer outra regra deste arquivo em conflito
TESTE = em teste, siga em todo vídeo novo. FIXO = já deu certo, continue seguindo.
- [TESTE] GANCHO: a primeira frase tem no máximo 8 palavras (antes eram 12) e já diz a coisa mais absurda que o bicho faz. O 1º quadro mostra o bicho fazendo isso. <!--ajuste nv-gancho-1 2026-12-21 46.83-->
- [TESTE] DURAÇÃO: faça os Shorts com 25 a 28 segundos (antes ia até 35). Corte contexto, nunca a resposta do gancho. <!--ajuste nv-ret-1 2026-12-21 59-->

## FORMATO NOVO DE SHORT (20/12/2026) — VALE MAIS que QUALQUER regra antiga em conflito (final com pergunta, "cta", duração, ritmo)
Motivo: 168 Shorts, quase todos travados em ~1.000 views, sem tema que ganhe. Só a píton-espiã passou (3.798): ANIMAL com reviravolta. Paisagem/lugar dos EUA/geologia sem bicho flopa (5 a 1.000). Meta: passar de 60% em "continuaram assistindo".
- Duração: 25 a 35 s (70 a 85 palavras), voz do Antonio desde o 1º frame. Cortar pausas acima de 0,5 s.
- Cena: troca a cada 2 a 3 s, só clipe em movimento (se só houver foto, troque de tema).
- 0-2 s GANCHO: até 12 palavras, a parte mais absurda + a cena mais forte do vídeo.
- 2-10 s CONTEXTO: onde, quem e um número concreto.
- 10-12 s VIRADA: troca de cena com whoosh ("e o pior é que...", "mas o motivo é outro").
- 12-25 s RESPOSTA: entrega o que o gancho prometeu (nunca prometer e não entregar).
- 25-28 s: "Segue o Nunca Visto." (falado, curto; NÃO usar "cta": true nem nada vermelho).
- 28-30 s LOOP: a última frase emenda na primeira. SEM pergunta pro público (vale mais que o "final com pergunta" antigo).
- Tela: clipe em ~80% da altura com faixa borrada fina; texto do topo = gancho resumido (Anton, branco + ciano/amarelo/laranja); legenda GRANDE de até 3 palavras com a palavra-chave em amarelo; nada vermelho.
- Som: trilha baixa que muda na virada, 1 whoosh e 1 stinger.
- Título: o bicho no começo + a reviravolta, 5 a 8 palavras (ex.: "Pra achar essa cobra, usaram outra cobra como espiã").
- TEMAS: só ANIMAL com algo extremo/estranho/reviravolta (cobras, tubarões, predadores, bicho que vive muito, bicho que faz algo inesperado). Corpo humano só se tiver reviravolta forte. CORTADO: lugar, paisagem, geologia, clima, espaço sem bicho ou pessoa. O rodízio de categorias antigo fica SUSPENSO durante o teste.
- Cada tema só vale se houver clipe REAL em movimento e liberado; se não houver, pule para o próximo da lista de SUGESTÕES.
- TESTE: 1 semana (até 27/12/2026), 1 Short por dia nesse formato. Anote no HISTORICO.md "formato NOVO 20/12". Comparar views com a média antiga (~1.000).
- O qc.py já foi ajustado a este formato (25-36 s, sem pergunta obrigatória no fim).

## QUALIDADE (desde 04/11/2026 — meta: sair dos 300-1.000 views)
- VOZ: o tts_lines.py agora usa uma voz neural natural (sozinho). Não mude. Se a voz neural falhar, NÃO publique (nunca usar a voz antiga piper, que é robótica) — tente de novo mais tarde e avise no relatório. Escreva o roteiro como fala: frases curtas e naturais, com vírgula e reticências onde se respira; nada de frase em lista ou telegráfica.
- EFEITOS: o render.py já coloca um "whoosh" em toda troca de cena. No spec.json marque "impacto": true na cena do FATO MAIS SURPREENDENTE (só 1) e, quando combinar, "efeito": explosao | trovao | agua | vento | coracao | grave | brilho na cena certa.
- RITMO DA IMAGEM rápido (cena longa vira 2 tomadas sozinha), mas a FALA calma e clara: no máximo 2,8 palavras por segundo no vídeo inteiro (o qc.py confere). Nunca encurte frase cortando palavra.
- EXPLICAR SEM PULAR ETAPA (pedido do Thiago): cada frase leva à próxima, na ordem: o que é -> onde/quando -> por que acontece -> o número que impressiona -> o que isso significa. Se o espectador precisar saber algo para entender a próxima frase, essa informação TEM que vir antes. Termos difíceis: explique em 4 ou 5 palavras simples. Pode durar até 50 segundos se precisar para explicar direito.
- REVISÃO AUTOMÁTICA OBRIGATÓRIA: depois do render rode "python3 qc.py spec.json out". Só publique se sair APROVADO. Se sair REPROVADO, corrija o que ele listar e renderize de novo (até 3 vezes). O Thiago NÃO revisa os vídeos antes de ir ao ar: o robô é o único filtro.
- Antes de publicar, leia o roteiro como alguém de 14 anos que nunca ouviu falar do assunto: entendeu tudo de primeira? Se não, reescreva.
- FINAL: última cena com pergunta que DIVIDE opinião ("Você entraria nesse lago?", "Você teria coragem?") — comentário empurra o vídeo. Quando der, a última frase emenda no gancho (faz assistir de novo).
- 1º SEGUNDO (regra do Thiago, 16/11/2026, para reter o público): o vídeo COMEÇA na imagem mais impactante do vídeo inteiro, já na primeira cena, sem logo, sem tela de título, sem fade e sem cena de introdução. A primeira frase falada é a mais forte. Se a pessoa precisar de 3 segundos para entender o que é, ela já pulou. Ao montar o spec.json, a cena 1 é a imagem de maior impacto; o fato que ela mostra pode ser explicado depois, mas a imagem tem que aparecer primeiro.

## DIAGNÓSTICO 08/12/2026 — VALE MAIS que regras antigas em conflito
Dado do Studio (28 dias): quase todo Short trava em ~1.000 views, com retenção de 44% ou de 96%. Quem decide é o "continuaram assistindo" (hoje 46-51%; abaixo de 40% o vídeo some do feed). Meta: 60%+. Ou seja: o que importa são os 2 PRIMEIROS SEGUNDOS, não o meio.
- CENA 1 (até 1,5 s): a coisa mais estranha/chocante do vídeo, GRANDE, nítida e em MOVIMENTO (vídeo, nunca foto parada; se só tiver foto, escolha outro assunto). Nada de paisagem aberta, céu, mapa ou gráfico na cena 1.
- 1ª FRASE: até 8 palavras, com contradição ou ameaça direta a "você" ("Seu corpo faz isso 100 vezes por segundo"). Proibido abrir com nome de lugar, data ou "Cientistas...".
- TÍTULO DA CENA 1 = mesma ideia da 1ª frase (número ou choque, até 3 palavras por linha).
- FINAL EM LOOP OBRIGATÓRIO: a última frase termina de um jeito que a 1ª frase completa ("...e é por isso que" → volta pro gancho). A pergunta que divide opinião vem ANTES dessa última frase.
- TEMAS QUE MAIS TRAZEM INSCRITOS: CORPO HUMANO ("você", seu corpo, bebê, sono, cérebro) e "JÁ PENSOU EM SER...?" de bicho famoso. A cada 3 Shorts, pelo menos 1 é de corpo humano (respeitando o rodízio).
- VÍDEO LONGO: pausado. Os últimos longos tiveram 59, 72 e 415 views. Não produzir longo até o Thiago pedir.
- NUNCA publicar o mesmo vídeo duas vezes: antes do push confira se já não existe arquivo em publicar/ e se o título não está no HISTORICO.md.

## GANCHO AUTOMÁTICO (25/11/2026) — reforço pedido pelo Thiago (retenção 48,7%, meta 60%)
O render.py e o qc.py já forçam: voz começa no 1º instante, título e legenda já aparecem no 1º quadro, 1ª cena abre com zoom em movimento e corta em 1,4s.
Você tem que: 1ª frase com NO MÁXIMO 12 palavras trazendo o fato mais forte; "title" da 1ª cena com NO MÁXIMO 3 palavras por linha (número ou choque, ex.: "VIVE|400 ANOS"); 1ª cena = a imagem mais impressionante do vídeo. O qc.py reprova se não cumprir.
CAPA DO SHORT (25/11/2026): o render.py gera out/capa.jpg (1ª cena + título, sem legenda). Publique junto como publicar/NOME.jpg. O título da 1ª cena É a capa: número, extremo ou contradição ("ATÉ 900 KG", "QUASE 12 ANOS"), nunca vago ("O BEIJO DA FAMÍLIA"). A 1ª cena tem que mostrar o bicho/objeto GRANDE, bem iluminado e nítido (nada escuro ou pequeno).

## ESTRATÉGIA PARA RETENÇÃO (22/11/2026) — VALE MAIS que regras antigas em conflito
Problema: 51,5% deslizam nos primeiros segundos; 94,7% das views vêm do feed de Shorts; público: homens de 25 a 34 anos, 92% novos. Meta: retenção de 48,5% para 60%+.
- RODÍZIO DE FORMATO (nunca dois iguais seguidos; veja o formato do último vídeo no HISTORICO.md): 1) FILMADO DE VERDADE (cena real impressionante), 2) MITO OU VERDADE, 3) ESCALA ABSURDA (comparar tamanho/número com algo do dia a dia), 4) MISTÉRIO (pergunta que prende até o fim), 5) "JÁ PENSOU EM SER...?" (ex.: ser um astronauta, um mergulhador, uma célula), 6) 3 COISAS SOBRE UM BICHO. Anote o formato no HISTORICO.md.
- RECORTE (teste de 2 semanas, até 06/12/2026): "ciência e natureza filmada de verdade", com ênfase no BRASIL quando houver imagem livre (Amazônia, Pantanal, Fernando de Noronha, fenômenos do Brasil). Prefira temas que tocam quem assiste: Brasil, "você", corpo, casa, dia a dia.
- GANCHO: o 1º segundo traz o fato mais forte ou uma contradição ("25 graus pra ele é emergência"). Nunca abra com informação neutra. O melhor fato vem logo no começo. Um fato novo a cada 3 a 4 segundos, sem repetir a mesma ideia em duas telas. Humor leve quando combinar.
- FINAL EM LOOP: a última frase emenda no começo do vídeo. Mantenha a pergunta que divide opinião.
- TÍTULO: contraste, paradoxo ou aflição, falando com "você". Varie o começo; nunca sempre "Esse/Essa...".
- NÃO use mais a chamada "Segue o canal pra ver o que você nunca viu" falada (substitui a regra antiga do EVITAR). Nunca usar vermelho em nada (selo, texto, botão): NÃO use "cta": true em nenhuma cena do spec.json (é o botão vermelho SEGUE O CANAL).
- DURAÇÃO: alterne entre ~20-25 s e 28-40 s e anote no HISTORICO.md qual foi cada um, para comparar a retenção.
- Fatos só de fonte oficial (NPS, NASA, NOAA, ICMBio, universidades), sem inventar número. Varie ângulo, estrutura e formato (o YouTube derruba conteúdo repetitivo).
- Vídeo longo (3-5 min, 1 por semana) e capa A/B ainda NÃO são automáticos: ficam como próxima etapa, combinar com o Thiago.

## TRILHA SONORA (23/11/2026)
- O render.py já põe trilha sem direitos autorais (pasta musica/, Kevin MacLeod CC BY) em TODO Short, escolhida pelo CLIMA do vídeo (opcional no spec.json: "trilha": "espaco"|"natureza"|"leve"|"corpo"|"escala"|"misterio"|"perigo"; se não puser, o render escolhe pelo texto). Espaço/natureza=Floating Cities, leve/corpo=Dreamy Flashback, escala=Constancy, mistério=Hidden Past, perigo=Ossuary, e ela ABAIXA sozinha quando o narrador fala (sidechain) e sobe nas pausas. O yt.py põe o crédito do artista na descrição sozinho. Não mexa nisso, não apague a pasta musica/ e não escreva o crédito na mão. Para vídeo longo (longos/), use a mesma pasta e a mesma regra de volume.

## ESPAÇO (atualizado em 03/11/2026)
A semana só de espaço foi testada e as views caíram (de ~1.000 para 100-350). Voltou o rodízio normal de categorias.
- Espaço entra no máximo 1 a cada 4 vídeos, e só assunto de PERIGO ou ABSURDO (buraco negro engolindo estrela, asteroide perto da Terra, estrela em velocidade absurda) — os únicos de espaço que passaram de 800 views.
- Nunca 2 vídeos de espaço seguidos.
- (08/11/2026, o Thiago reclamou: "só vejo espaço") Conta como ESPAÇO tudo que tem Lua, planeta, NASA no título, satélite, astronauta ou "visto do espaço". O robô estava escolhendo tema pelo banco de imagens da NASA e caindo em espaço quase todo dia. PROIBIDO espaço nos próximos 5 vídeos. Prioridade agora: TERRA e ANIMAIS (vulcão, raio, tempestade, caverna, deserto, bicho com comportamento absurdo, corpo humano). Imagem de bicho/natureza pode vir do Wikimedia Commons, Pexels ou Pixabay — não precisa ser NASA. Não use "NASA" no título.
- RODÍZIO FIXO (depois da pausa): olhe a categoria do ÚLTIMO vídeo no HISTORICO.md e faça a próxima desta ordem: TERRA (vulcão, raio, caverna, deserto, fenômeno) → ANIMAL → CORPO HUMANO → OCEANO → ANIMAL → ESPAÇO (perigo/absurdo) → volta pra TERRA.

## SUGESTÕES DE VÍDEO
- [x] (RETENÇÃO 26/12) golfinhos que pescam junto com pescadores em Laguna (SC). Confirme os fatos em fonte confiável e só faça se houver clipe real, livre e em movimento; senão pule.
- [x] (RETENÇÃO 26/12) ratos-gigantes africanos treinados para achar minas. Confirme os fatos em fonte confiável e só faça se houver clipe real, livre e em movimento; senão pule.
- [x] (RETENÇÃO 26/12) o peixe rêmora usado por pescadores para pegar tartarugas. Confirme os fatos em fonte confiável e só faça se houver clipe real, livre e em movimento; senão pule.
- [x] (RETENÇÃO 26/12) abelhas treinadas para farejar explosivos. Confirme os fatos em fonte confiável e só faça se houver clipe real, livre e em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) píton com 122 ovos. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) cães farejadores de píton. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) o bisão que fere mais gente que o urso. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) a lampreia caçada com o próprio cheiro. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) a tartaruga-jacaré que pesca com a língua. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) o peixe-cobra que respira ar. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) o sapo que congela e volta a viver. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) o esquilo com o sangue abaixo de zero. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) o urso que come 40 mil mariposas. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) o elefante-marinho que dorme afundando. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) o caranguejo de sangue azul. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) a areia que é cocô de peixe. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) as moscas estéreis contra a bicheira. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [x] (FORMATO NOVO 20/12) a carpa que trocou de nome. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] (FORMATO NOVO 20/12) a coruja que imita cascavel. Confirme os fatos em fonte oficial e só faça se houver clipe real em movimento; senão pule.
- [ ] Crie um vídeo hiper-realista inspirado na gameplay de GTA 6. A câmera está no banco de trás de um carro, com uma pessoa gravando pelo celular a movimentação das ruas de Vice City. Trânsito, carros esportivos, pedestres e iluminação natural de Miami. Estilo cinematográfico, câmera de celular na mão, (12/11/2026)
- [x] PEDIDO DO THIAGO (fazer no PRÓXIMO vídeo, vale mais que o rodízio e a regra de espaço): COMPARAÇÃO DO TAMANHO DOS PLANETAS DO SISTEMA SOLAR. Gancho: muita gente acha que a Terra é um dos maiores planetas, mas 4 planetas são MUITO maiores (Júpiter, Saturno, Urano, Netuno). Mostre em ordem crescente: Mercúrio, Marte, Vênus, Terra (a maior das rochosas), Netuno, Urano, Saturno, Júpiter. NÃO inclua o Sol (o Thiago pediu: todo mundo já sabe que ele é o maior); o vídeo termina em Júpiter, o maior planeta. Use números simples e confirmados na NASA (ex.: quantas Terras cabem lado a lado no diâmetro de Júpiter; quantas Terras cabem dentro dele). Use imagens/vídeos REAIS da NASA de cada planeta e, se achar, a ilustração oficial da NASA de comparação de tamanhos (selo IMAGEM ILUSTRATIVA). Pode durar ATÉ 75 SEGUNDOS para explicar tudo direito (só neste vídeo, a regra de 28-40s não vale).
- [x] Sugestão de vídeo para hoje: BURACO NEGRO engolindo uma estrela (evento de ruptura por maré). Gancho de medo no 1º segundo. Use vídeo/simulação de alta qualidade da NASA SVS ou ESO com selo "IMAGEM ILUSTRATIVA". (01/11/2026)
- [x] Sugestão de vídeo para hoje: células HeLa, as células humanas "imortais". Em 1951, tiraram células do tumor de Henrietta Lacks sem ela saber. Ela morreu meses depois, mas as células dela continuam se multiplicando em laboratórios até hoje e ajudaram a criar a vacina da pólio. Gancho: "Essa mulher mo (21/10/2026)

## O QUE PROCURAR
- Gancho com NÚMERO FORTE ou RECORDE/EXTREMO logo na primeira frase (ex.: "vive mais de 250 anos", "o mais fundo", "o único que..."). Esse formato deu mais views (tubarão-da-groenlândia, ~1.700).
- Isso vale para mais ou menos METADE dos vídeos. A outra metade continua livre para assuntos interessantes e pouco falados, que quase ninguém conhece (como HeLa), mesmo sem recorde. Prefira o raro e surpreendente ao óbvio.
- Varie o tipo de assunto entre os vídeos seguidos (animal, oceano, espaço, Terra, corpo humano, história da ciência). Não repita o tema principal de nenhum dos últimos 10 vídeos.

## HISTÓRICO DE ASSUNTOS (já feitos, NUNCA repetir o assunto, mesmo com outro título ou imagem)
O feed público mostra só os últimos 15 vídeos, então vídeos mais antigos são esquecidos. Esta lista é a memória completa: confira ela E o feed antes de escolher. Depois de publicar, acrescente aqui uma linha com o assunto do vídeo novo (e commite junto).
- delta do Atchafalaya (terra nova na Louisiana)
- cachoeira submarina do Estreito da Dinamarca
- sombra da Lua vista do espaço (eclipse 2017)
- fumaça de incêndios do Canadá cruzando o Atlântico
- astronauta que cresce até 5 cm no espaço
- ganso-de-cabeça-listrada voando sobre o Himalaia
- submarino à deriva 31 dias em 1969
- lagos do Alasca que soltam metano que pega fogo
- helicóptero Ingenuity em Marte (72 voos)
- Mar de Aral que sumiu
- células HeLa / Henrietta Lacks
- ilha-vulcão que explodiu (fumaça a 58 km)
- tempestade de poeira cobrindo um quarto de Marte
- gelo que some e elevaria o mar 170 m
- montanha que perdeu 400 m num dia
- Sol cuspindo nuvem (ejeção de massa coronal)
- rachadura de 110 km na Antártida
- tubarão-da-groenlândia (mais de 250 anos)
- polvo de águas profundas que guardou os ovos por 53 meses (Graneledone boreopacifica)
- ossos do astronauta e exercício no espaço (esteira com cordas)
- Anomalia do Atlântico Sul (ponto fraco do campo magnético sobre o Brasil)
- sonda DART da NASA que bateu no asteroide Dimorfos (órbita 33 min mais rápida)
- lula-de-nadeira-grande (Magnapinna, braços 20x o corpo)
- sifonóforo gigante de 46 m (animal mais comprido já registrado, Ningaloo 2020)
- migração de zebras Okavango–Makgadikgadi (cercas 1968-2004)
- rio Colorado que parou de chegar ao mar e recebeu água de propósito (2014)
- Voyager 1 a 1 dia-luz da Terra (conserto da memória em 2024)
- maior esponja já encontrada (esponja-de-vidro do tamanho de uma van, Havaí 2015)
- Duobrachium sparksae: ctenóforo descrito só por vídeo (NOAA, 2015)
- anéis de Saturno sumindo (chuva de anel, NASA 2018)
- coral-negro que vive mais de 4 mil anos (Leiopathes, NOAA)
- quíton predador (Placiphorella, NOAA Papahānaumokuākea 2025)
- buraco negro que rasgou uma estrela (evento de ruptura por maré ASASSN-19bt, TESS)
- Grande Mancha Vermelha de Júpiter (tempestade com mais de 100 anos, encolhendo e ficando mais alta)
- tempestade solar de 1859 (Carrington) e a de 2012 que errou a Terra
- pepino-do-mar que nada (monstro galinha sem cabeça, Enypniastes, NOAA)
- Grande Lago Salgado de Utah encolhendo (NASA SVS, recorde de baixa 2022)
- raios que sobem de tempestades: sprites, jatos azuis e fantasmas verdes vistos da ISS (NASA ScienceCast, 2026-11-05)
- rio Klamath: 4 represas derrubadas (maior remoção do mundo), salmões voltando (NASA SVS 15027, 2026-11-05)
- peixe que anda no fundo do mar (armored searobin, NOAA; tamboril de Schaefer também "caminha", 2026-11-05)
- lulas Illex que se atacam e lagosta comendo os pedaços (squid storm, NOAA Deep Connections 2019, 2026-11-06)
- pinguim-imperador que mergulha mais de 500 m e baixa o coração a ~6 batidas/min (Jessica Meir, NASA JSC, 2026-11-06)
- tsunami de Kamchatka detectado pelo céu (GUARDIAN, NASA SVS 5625; SWOT, 2026-11-06)
- lulas-do-Havaí bebês na ISS, experimento UMAMI (NASA, CRS-22, 2026-11-07)
- formigas-de-correição que fazem ponte viva com o corpo (Eciton burchellii, Garnier et al. 2013 PLOS, 2026-11-12)
- megarraio de 829 km, o raio mais longo já registrado (Texas–Kansas City, 22/10/2017, OMM 2025, NOAA GOES-16, 2026-11-13)
- tecido de coração humano feito de células-tronco que "envelheceu" após 30 dias na ISS (heart-on-a-chip, PNAS 2024, Johns Hopkins; vídeo NASA CRS-27 EHT, 2026-11-15)
- tetraz greater sage-grouse que infla bolsas de ar no peito na dança de acasalamento (lek, BLM/USFWS, 2026-11-15)
- cigarras periódicas de 17 anos (Magicicada, Brood X; dupla emergência 2024 XIII+XIX, 1ª desde 1803; vídeos NPS, 2026-11-16)
- colapso da cratera do Kīlauea em 2018 (62 desabamentos de magnitude 5, Halemaʻumaʻu de 85 m para ~500 m de fundo, 2,5 km de largura; vídeos USGS HVO, 2026-11-16)
- mais da metade dos ossos estão nas mãos e nos pés (27 por mão, 26 por pé = 106 de 206; filme de raio-X em movimento, Oxford 1945, Wellcome Collection, 2026-11-16)
- vespa-caçadora-de-tarântulas (Pepsis thisbe): paralisa a tarântula, bota 1 ovo, larva come a aranha viva por semanas (vídeos NPS Grand Canyon, 2026-11-17)
- rampa do USGS que cria deslizamentos de lama de propósito (debris-flow flume, Oregon, 95 m, até 40 t, ~36 km/h; Armero/Nevado del Ruiz 1985 citado; vídeos USGS OFR 2007-1315, 2026-11-17)
- neutrófilo (glóbulo branco) caçando e engolindo bactéria; 100 bilhões por dia; redes de DNA (NETs, Brinkmann 2004); vídeo Andrei Savitsky CC BY 4.0, 2026-11-17)
- ursos-negros de Yosemite que arrombam carros (1998: ~1.600 incidentes, US$ 660 mil; minivans 7% dos carros e 29% dos arrombamentos, Breck 2009; vídeos NPS "Bears in Cars", 2026-11-18)
- incêndio que cria a própria tempestade (pirocumulonimbo/pyroCb: raios, ventos, tornados, fumaça na estratosfera; CIRA/NOAA, CIMSS, NASA FIREX-AQ, 2026-11-18)
- morcegos da caverna Bracken que aparecem no radar como chuva (15 milhões, Tadarida brasiliensis, 160 km/h McCracken 2016; radar NWS KEWX, USFWS, USGS, 2026-11-19)
- pegadas humanas de 21-23 mil anos em White Sands ("pegadas fantasmas", mamute e preguiça-gigante; Bennett 2021, Pigati 2023 USGS; vídeos B-roll NPS, 2026-11-19)
- ressonância magnética em tempo real: corpo filmado por dentro (trompa, coração, gole com suco de abacaxi/manganês); 1ª ressonância de 1977 ~5 h, 2010 Max Planck 50/s, hoje até 100/s; vídeos Biomedizinische NMR CC BY-SA e Hirsch 2021 CC BY, 2026-11-20)
- furão-de-patas-negras clonado (Elizabeth Ann 2020 e Antonia, clone de Willa com células de 1988, teve filhotes em 2024; extinto em 1979, redescoberto 1981 pelo cachorro Shep, 18 restantes em 1987; vídeos USFWS PD, 2026-11-20)
- hospital de tuberculose dentro da Mammoth Cave (1842-43, Dr. John Croghan, casas de pedra a 56 m, 5 mortos, Pedra do Cadáver; vídeos NPS, gravura 1877 LOC, 2026-11-20)
- bisão de Yellowstone, o animal que mais fere pessoas no parque (900 kg, 55 km/h, 23 m de distância; caça do séc. 19, só ~2 dúzias em 1902; vídeos NPS, 2026-11-21)
- dunas que cantam / areia que zumbe (Great Sand Dunes, Colorado; avalanche de areia, ~3 dúzias de lugares no mundo, Marco Polo no Gobi; som real NPS, 2026-11-21)
- Phineas Gage: barra de ferro de 1,10 m e ~6 kg atravessou a cabeça em 1848 e ele sobreviveu ~12 anos, personalidade mudou (reconstrução 3D Van Horn 2012 PLOS ONE CC BY; crânio em Harvard, 2026-11-22)
- pika-americano que faz pilhas de feno para o inverno (até ~1 m) e pode morrer com algumas horas a ~25 °C (NPS Craters of the Moon/Mount Rainier/Valles Caldera; ESA 2019, 2026-11-22)
- pedras que andam sozinhas no Racetrack Playa, Vale da Morte (até 320 kg, empurradas por placas de gelo finas + vento fraco; GPS, Norris 2014 PLOS ONE; vídeo NPS + fotos NASA GSFC; formato MISTÉRIO, 39 s, 2026-11-22)
- mãe jacaré que tira os filhotes do ninho com a boca + temperatura do ninho decide o sexo (~33 °C machos, ~29 °C fêmeas; câmera escondida NPS Everglades 2021, fotos NASA KSC; formato FILMADO DE VERDADE, 34 s, 2026-11-23)
- raio cai sim duas vezes no mesmo lugar (Empire State ~23/ano NWS; Grand Canyon ~25 mil/ano NPS; árvore com para-raios NPS Andersonville; raio a 10-15 milhas da tempestade; Brasil ~78 milhões/ano ELAT/INPE; formato MITO OU VERDADE, 29,5 s, 2026-11-23)
- cabras-da-montanha do Parque Olympic levadas de helicóptero (12 soltas nos anos 1920, >1.000 em 1983, atraídas pelo sal do xixi/suor humano, ataque fatal 2010, 325 translocadas 2018-2020; vídeos NPS Olympic/Glacier; formato MISTÉRIO, 34,9 s, 2026-11-23)
- besouro-bombardeiro vomitado vivo pelo sapo (Pheropsophus jessoensis, jato quente ~100 °C, 43% dos sapos vomitaram, 12-107 min, maiores escapam mais; vídeos Sugiura & Sato 2018 Biology Letters CC BY; pedido do Thiago; formato FILMADO DE VERDADE, 34,7 s, sem pergunta no final, 2026-11-24)
- formiga-mandíbula-de-armadilha que pula de boca pra fugir da formiga-leão (Odontomachus; mandíbula até 64 m/s ~230 km/h em 0,13 ms, Patek 2006 PNAS; 15% das fugas por salto, Larabee & Suarez 2015 PLOS ONE CC BY; vídeo Katja Schulz CC BY 2.0; formato ESCALA ABSURDA, 27,7 s, 2026-11-24)
- caçadores de furacões da NOAA: avião que entra de propósito no furacão (turbulência no Milton 2024, NOAA43; 1º voo 1943 Duckworth sem autorização e medalha; NOAA42 no Hugo 1989, motor em chamas, caiu a ~240 m, 6,8 t de combustível descartadas, todos vivos; formato JÁ PENSOU EM SER...?/FILMADO, 38,6 s, 2026-11-24)
- cão-da-pradaria: colônia do Texas ~1900 com ~400 milhões e ~400 km (Bailey; TPWD/TTU), "beijo" de reconhecimento da família, 18 espécies numa colônia em 1 ano (câmeras NPS Wind Cave), envenenado como praga mas espécie-chave (vídeos NPS Bryce Canyon/Valles Caldera/Wind Cave; formato 3 COISAS SOBRE UM BICHO, 34,4 s, 2026-11-24)
- Grand Canyon cheio de nuvens (inversão térmica total: ar frio preso no fundo sob ar quente, neblina até a borda; 11/12/2014; NASA EO: guardas esperaram anos; vídeos NPS B-roll; formato FILMADO DE VERDADE, 33,7 s, 2026-11-25)
- grito do uapiti/elk (bugle) com dois sons ao mesmo tempo: grave ~145 Hz das cordas vocais + apito ~1.426 Hz (quase 10x), laringe grande não explica, apito aerodinâmico (Reby 2016 J Exp Biol); macho ~320 kg; som real tocado (vídeos NPS Neal Herbert/Rocky Mountain); formato MISTÉRIO, 37,4 s, 2026-11-25)
- bebê dentro da barriga: boceja (4D, Reissland 2012 PLOS ONE, 24 semanas), mexe os dedos (21 semanas), engole o líquido amniótico, que depois de ~20 semanas é principalmente xixi do próprio bebê (March of Dimes, StatPearls; ≥ meio litro/dia perto do parto); ultrassons Wolfgang Moroder CC BY-SA 3.0; formato 3 COISAS, 30,7 s, 2026-11-25)
- maior ninho de águia já medido (águia-careca, St. Petersburg/Flórida 1963, 2,9 m x 6 m, >2 toneladas, Guinness/FWC; ninho de ~30 anos no KSC, filhote 10-12 semanas; vídeo 4K NASA KSC B-roll 2026; formato ESCALA ABSURDA, 35,3 s, 2026-11-26)
- queda de rocha de Happy Isles, Yosemite 1996: 90 mil toneladas, queda livre ~550 m, impacto ~400 km/h, vento de até 450 km/h derrubou ~1.000 árvores, 1 morte, sismógrafos a 200 km (NPS, USGS, Berkeley; vídeos NPS; formato MISTÉRIO, 44,2 s, 2026-11-27)
- onça-parda/suçuarana que não ruge e solta piados (maior felino que ronrona; >80 kg; todos os biomas do Brasil; maior área das Américas; som real de suçuarana jovem NPS Yellowstone + câmeras NPS; formato FILMADO DE VERDADE/som real, 37,1 s, 2026-11-27)
- terremoto do Alasca de 1964: chão subiu até ~11 m em 4,5 min (M9,2, maior dos EUA, 2º do mundo; afundou até 2,4 m; medido pela linha das cracas, >800 medições, Plafker USGS PP 543-I; vídeo USGS PD; formato ESCALA ABSURDA, 39,1 s, 2026-11-27)
- urubu: cocô nas pernas para esfriar (urohidrose), intestino com ácidos que destroem antraz/botulismo/cólera, urubu-de-cabeça-vermelha sente cheiro a mais de 1,6 km e o de cabeça-preta segue e rouba (NPS NETN/Big Bend; vídeo NPS Grand Canyon + fotos NASA KSC; formato 3 COISAS SOBRE UM BICHO, 31,2 s, 2026-11-28)
- ouro feito em colisão de estrelas de nêutrons (kilonova GW170817, 17/08/2017: tremor no espaço/ondas gravitacionais + clarão do Fermi 1,7 s depois, 130 milhões de anos-luz, NGC 4993; cada estrela com mais massa que o Sol no tamanho de uma cidade; 1 cm³ pesa mais que o Everest; sinais de ouro e platina; vídeos NASA SVS 12740/14884/11530; ESPAÇO, formato MISTÉRIO, 36,3 s, 2026-11-29)
- cascavel-das-madeiras mãe: filhotes nascem vivos (6-12, NPS), mãe fica até 2 semanas até a 1ª troca de pele (TWRA), creches de fêmeas, filhotes seguem o cheiro da mãe até a toca (Northeastern Naturalist), chocalho até 50x/s (NPS GRCA); vídeos NPS Catoctin/Grand Canyon; formato FILMADO DE VERDADE, 35,8 s, 2026-11-29
- Amazônia segurando tornados: EUA ~1.200 tornados/ano (NSSL), centro da América do Sul com tempestades fortes frequentes mas poucos tornados; floresta/terreno áspero (rugosidade ~1 m vs mar ~0,0001 m) freia o vento perto do chão; terreno liso no modelo = até +203% de potencial de tornado (Li, Chavas et al. 2024 PNAS; NSF); vídeos NASA Goddard lidar Amazônia + SVS 5593, fotos NSSL; TERRA, formato MISTÉRIO, 38,2 s, 2026-11-29
- lobos de Yellowstone capturados de helicóptero para pôr coleira (dardo com sedativo, ~5 min; pesam, medem dentes, sangue; acorda em ~30 min; ~30% de cada alcateia com coleira; última alcateia morta em 1926, 31 lobos do Canadá em 1995-96; vídeos NPS 2012 PD + Collaring a Wolf + Neal Herbert; ANIMAIS, formato FILMADO DE VERDADE, 37,4 s, 2026-11-30)
- bombardeio da lava do Mauna Loa em 1935 (Jaggar pediu ao exército; 27/12/1935, 10 biplanos, 20 bombas de 275 kg + 20 de mira, a ~2 km da boca; lava ia 1,6 km/dia rumo a Hilo; parou 6 dias depois; hoje: coincidência; bomba de mira achada em 1939, 1977 e 2020; vídeos NPS/USGS 2022 e filme HVO 1942; TERRA, formato MISTÉRIO, 41,8 s, 2026-11-30)
- carneiro-selvagem/bighorn: chifres de até ~14 kg pesam mais que o resto do esqueleto, nunca caem, anéis de idade, macho gasta a ponta na pedra (brooming), choque a até 64 km/h, crânio de duas camadas (NPS COLM/ROMO, NatGeo; vídeos NPS Neal Herbert/Rader Lane; ANIMAIS, formato ESCALA ABSURDA, 35,8 s, 2026-12-01)
- espirro a 360 km/h é mito: filmado com câmera de alta velocidade (shadowgraph), o mais rápido a 4,5 m/s (~16 km/h), nuvem visível até ~60 cm, pimenta não fez nenhum dos 20 primeiros voluntários espirrar, punho divide a nuvem (Tang et al. PLOS ONE 2013/2011, Popular Science; vídeos CC BY; CORPO HUMANO, formato MITO OU VERDADE, 35,3 s, 2026-12-01)
- grou-americano criado por gente fantasiada e ensinado a migrar atrás de ultraleve (16 aves em 1941; boneco de cabeça de grou para não se apegar a humanos; 2001 Wisconsin–Flórida ~1.900 km, 5 voltaram sozinhos na primavera; USFWS/USGS; vídeo USGS Patuxent PD + foto USFWS PD; ANIMAIS, formato FILMADO DE VERDADE, 39,5 s, 2026-12-02)
- tartaruga-do-deserto que pode morrer se pegarem no colo (guarda água na bexiga como cantil, adulto passa mais de 1 ano sem beber; assustada faz xixi de defesa e perder a reserva pode ser fatal; proibido pegar, exceto para tirar da estrada; NPS Mojave/Joshua Tree; vídeos NPS JOTR; ANIMAIS, formato FILMADO DE VERDADE, 29,8 s, 2026-12-02)
- Domingo Negro 14/04/1935 (Dust Bowl): parede de poeira de centenas de metros a 80-100 km/h virou o dia em noite, não se via a mão, carros paravam por eletricidade estática, menino perdido bateu na porta da própria casa (Tommy Peckham), 1º uso de 'Dust Bowl' (AP, 15/04/1935); NWS Norman/Dodge City; filme The Plow That Broke the Plains 1936 PD; TERRA, formato MISTÉRIO, 39,0 s, 2026-12-02
- tetraz-de-colar (ruffed grouse) que faz som de motor batendo as asas no ar sobre um tronco (até 50 batidas em 8-10 s, mini estrondos sônicos, som grave ~40 Hz que corujas mal escutam; som real NPS Yellowstone 'Drumbeats in the Forest'; ANIMAIS, formato FILMADO DE VERDADE/som real, 38,6 s, 2026-12-02)
- pingos: morros do Ártico com núcleo de gelo (lago seca, terra do fundo congela e o gelo empurra o chão; 'pequeno morro'; Ibyuk 49 m, ~1.300 anos, até 2,3 cm/ano, Mackay 1986; habitat de raposas; vídeos NPS/Dave Swanson; TERRA, formato ESCALA ABSURDA, 33,8 s, 2026-12-03)
- pontinhos de luz no céu azul = glóbulos brancos passando nos capilares na frente da retina (fenômeno entóptico do campo azul/Scheerer 1924; vermelhos absorvem luz azul, brancos deixam passar; aceleram com o pulso, AAO 2023; sangue filmado na retina humana, Bedggood & Metha 2019 PLOS ONE CC BY; céu NPS Grand Canyon; CORPO HUMANO, formato MISTÉRIO, 41,4 s, 2026-12-03)
- tatu-galinha (tatu-de-nove-bandas) que nasce sempre em quatro filhotes idênticos (1 óvulo que se divide em 4, mesmo DNA e mesmo sexo; prende a respiração até 6 min e atravessa riachos pelo fundo; pula ~1 m quando se assusta; Carnegie MNH, NPS LIRI/GUIS; fotos NPS Cumberland + NASA KSC, vídeo Machnitzki CC BY 3.0; ANIMAIS, formato 3 COISAS SOBRE UM BICHO, 34,3 s, 2026-12-04)
- Jewel Cave / Caverna das Joias: >350 km mapeados (354,59 km, 2024) e menos de 5% da caverna (NPS: 3-5%); achada em 1900 pelos irmãos Michaud seguindo um assobio de ar; caverna que respira (fluxo de ar pela pressão) usado para calcular o tamanho; pode ser a mais longa do mundo; exploradores até 4 dias embaixo (Deep Camp); vídeos NPS JECA; TERRA, formato MISTÉRIO, 39,2 s, 2026-12-04
- monstro-de-gila: saliva com exendina-4 (John Eng, anos 1990) virou exenatida, aprovada em 2005, 1º remédio da família GLP-1 (a do Ozempic); GLP-1 humano some em <2 min; 3-4 refeições por ano (NPS Tonto); vídeo USGS Wessells PD + foto NPS Saguaro; ANIMAIS, formato MISTÉRIO/descoberta, 37,8 s, 2026-12-06
- cabelo de Pele: fios de vidro vulcânico do Kīlauea (gotas de lava esticadas no ar; <1 mm de espessura, >1 m de comprimento; fontes de >300 m no episódio 23; caíram em Pāhala a ~32 km; tufos de até ~60 cm; arranham pintura de carro; USGS HVO Volcano Watch jan/2025; vídeos/fotos USGS PD; TERRA, formato FILMADO DE VERDADE, 34,1 s, 2026-12-06)
- Floresta Petrificada do Arizona: toras de >200 milhões de anos viraram quartzo (enterradas rápido, sem oxigênio, sílica de cinza vulcânica), ametista/citrino nas rachaduras, 'corte de motosserra' = quebraram como vidro quando o Planalto do Colorado subiu, ladrões devolvem pedras pelo correio dizendo que deu azar (conscience pile, Smithsonian); vídeos/fotos NPS PEFO; TERRA, formato MISTÉRIO, 41,6 s, 2026-12-07
- árvore Prometeu: pinheiro bristlecone de ~4.900 anos (4.862 anéis) derrubado em 1964 por Donald Currey com permissão do Serviço Florestal, a mais velha conhecida na época; viva antes das pirâmides de Gizé; NPS Great Basin (Prometheus Story); vídeos NPS Ranger Minute + filme do parque; TERRA/natureza, formato ESCALA ABSURDA, 39,4 s, 2026-12-08
- cordas vocais filmadas por dentro: batem >100 vezes/s ao falar (homem ~115, mulher ~200, nota aguda perto de 2.000; UMN Lions Voice Clinic, Cornell, NIDCD); vídeo de alta velocidade 2.000 imagens/s mostrado 200x mais lento (Ikuma/Kunduk LSU, Zenodo 4928535, CC BY 4.0) + estroboscopia e modelo 3D de ressonância (Fischer & Jordan, Zenodo 20283993, CC BY 4.0) + ilustração NIDCD; CORPO HUMANO, formato FILMADO DE VERDADE, 35,4 s, 2026-12-08
- urso na hibernação: até 7 meses sem comer, beber, fazer xixi ou cocô (NPS GRSM/Katmai); coração 8-10 batidas/min; rins quase param e a ureia vira proteína; sai até 1/3 mais magro sem perder músculo nem osso; filhotes nascem e mamam na toca (230-340 g); vídeos NPS Yellowstone (Neal Herbert, Jacob W. Frank) + NPS Big South Fork 'Black Bear Biology'; ANIMAIS, formato 3 COISAS/FILMADO, 33,0 s, 2026-12-09
- explosões hidrotermais de Biscuit Basin, Yellowstone (2024: passarela destruída, pedras de 1 m; 2026: rachadura de 18 m e poço fervendo; vídeos USGS/NPS, 2026-12-09)
- porco-espinho norte-americano: não atira espinhos (mito), ~30 mil espinhos com farpas viradas para trás que afundam sozinhas, rabo na cara do atacante, antibiótico natural (NPS Acadia, PNAS 2012; MITO OU VERDADE, 36,9 s, 2026-12-10)
- explosão de impacto filmada na Lua em 17/03/2013 (meteoroide de ~40 kg a ~90 mil km/h, 5 t de TNT, clarão visível a olho nu, cratera de 18,8 m achada pela LRO; >300 impactos registrados desde 2005; vídeos NASA SVS; ESPAÇO, formato FILMADO DE VERDADE, 39,0 s, 2026-12-10)
- reflexos de recém-nascido: Babkin (aperta as palmas, abre a boca; some até o 5º mês), Moro (abre os braços e puxa como abraço), preensão que quase aguenta o próprio peso, herança de primatas (MedlinePlus, PubMed; vídeos Commons Sage Ross/Keller CC BY-SA; CORPO HUMANO, formato 3 COISAS, 35,8 s, 2026-12-11)
- caititu/cateto (Pecari tajacu) que come cacto com espinho e tudo (dentes de ~5 cm, às vezes pisa para amassar espinhos; não é porco, família Tayassuidae; quase não enxerga, bando se reconhece esfregando o pescoço na glândula de cheiro perto do rabo; vive quase sem beber água; vídeo NPS Grand Canyon Rader Lane + fotos NPS Big Bend; ANIMAIS, formato FILMADO DE VERDADE, 32,1 s, 2026-12-12)
- Buraco do Diabo / Devils Hole: terremoto 7,6 no México (19/09/2022) fez ondas de ~1,2 m 5 min depois a ~2.400 km; caverna >150 m de fundo nunca mapeado; Japão/Indonésia/Chile também; peixe mais raro do mundo (pupfish), só 35 em 2013 (NPS; vídeos NPS/USGS; TERRA, formato MISTÉRIO, 42,2 s, 2026-12-13)
- orelhas humanas que ainda tentam se mexer: músculos vestigiais da orelha se ativam sozinhos para o lado do som (bebê chorando, passos), movimento < 1 mm filmado e ampliado, 'fóssil neural' de ~25 milhões de anos (Strauss et al. 2020 eLife CC BY; Frontiers 2025; cervo NPS Glacier; CORPO HUMANO, formato MISTÉRIO/FILMADO, 39,1 s, 2026-12-13)
- enchente-relâmpago no deserto com céu azul (NPS, TERRA, 2026-12-14)
- aranha-do-mar/picnogônido: tripas e órgãos dentro das pernas, oxigênio pela casca, tripa faz papel de coração, pai carrega os ovos (NOAA Ocean Exploration + Woods 2017; OCEANO, 3 COISAS, 32,1 s, 2026-12-15)
- píton-birmanesa dos Everglades caçada com 'cobras espiãs' (machos com rádio levam às fêmeas; fêmea de 5,36 m e 87 ovos em 2012; guaxinins -99,3%; vídeos USGS/NPS; ANIMAIS, MISTÉRIO, 33,8 s, 2026-12-16)
- estrada Going-to-the-Sun (Parque Glacier) sob até ~24 m de neve na Big Drift (NPS 2014/2016), limpeza de abril a maio/junho com previsão de avalanches (USGS), 24 avalanches em junho de 2014 (NPS); vídeos NPS; TERRA, formato ESCALA ABSURDA, 37,8 s, 2026-12-17
- cigarras periódicas (Brood X): 17 anos enterradas sugando seiva das raízes, saem com o solo a ~18 °C (64 °F), >1 milhão por acre, troca de pele (adulto sai quase branco), predadores não dão conta, filhotes caem e se enterram de novo (USDA FS, NPS, UConn; vídeos NPS Gettysburg + Catoctin; ANIMAIS, formato FILMADO DE VERDADE, 35,4 s, 2026-12-17)
- torres de pedra (hoodoos) do Bryce Canyon esculpidas pelo gelo: água congela em >170 noites/ano, cresce ~9% e racha a pedra; chuva ácida dissolve o cimento; queda de 400-500 t na trilha Wall Street em 2006 sem feridos; borda recua até ~1,2 m por século (1-4 pés) (NPS BRCA; vídeos NPS Wall Street/Mossy Cave/Two Bridges/Navajo Loop + fotos NPS; TERRA, formato FILMADO DE VERDADE, 37,0 s, 2026-12-18)
- caranguejo-ferradura (límulo): não é caranguejo, parente de aranhas e escorpiões; sangue com cobre que fica azul no ar e vira gel com toxina de bactéria (LAL), usado para testar vacinas e remédios injetáveis; milhares nas praias em maio e junho (USFWS, NOAA Ocean Today, NPS; vídeo NOAA Ocean Today Field Report Delaware Bay; ANIMAIS, formato NOVO 20/12, 29,6 s, 2026-12-20)
- elefante-marinho que dorme ~2 h/dia no mar e até 10 h na praia; cochilos de ~10 min em mergulhos de 30 min; no sono REM vira de cabeça pra baixo e desce girando como folha (espiral do sono); foge de tubarões e orcas; viagens de até 8 meses (Kendall-Bar 2023 Science, UCSC/NSF; vídeos NPS Point Reyes, cenas do mar ilustrativas; ANIMAIS, formato NOVO 20/12, 34,5 s, 2026-12-21)
- peixe-papagaio que faz cocô de areia branca (raspa algas do coral, 2ª fileira de dentes na garganta tritura, ~450 kg/ano por peixe grande, praias brancas do Havaí; NOAA; vídeo NOAA Earth Is Blue wk303 + praia NPS Dry Tortugas ilustrativa; ANIMAIS, formato NOVO 20/12, 33,6 s, 2026-12-21)
- moscas estéreis contra a bicheira (Cochliomyia hominivorax): aviões soltam milhões no Texas; pupas esterilizadas por radiação; fêmea acasala 1 vez; erradicada nos EUA em 1966, voltou em 03/06/2026 (USDA APHIS/NAL; vídeos USDA via DVIDS PD; ANIMAIS, formato NOVO 20/12, 28,1 s, 2026-12-22)
- peixe-cobra-do-norte / snakehead (Channa argus): anda na grama com corpo + nadadeiras, até 4 dias fora d'água, respira ar e pode se afogar se não subir; >85 cm; >1.200 retirados de um laguinho atrás de shopping em Crofton, Maryland, 2002 (USGS NAS/Circular 1251, FWS; vídeos Bressman 2019 IOB CC BY 4.0; ANIMAIS, formato NOVO 20/12, 28,2 s, 2026-12-22)
- morcego-vampiro (Desmodus rotundus) que regurgita sangue na boca da companheira faminta, mesmo sem parentesco; 2-3 noites sem comer pode matar; quem negou pode ficar sem (Carter & Wilkinson, NatGeo/NPR; vídeos Gerald Carter figshare 2067417 e PLOS Biology 2021, CC BY 4.0; ANIMAIS, formato NOVO 20/12, 27,3 s, 2026-12-23)
- carpa-prateada (silver carp) que pula até 3 m com barulho de motor e já quebrou ossos; veio da Ásia nos anos 1970 e escapou de criações; Illinois rebatizou de copi em 2022 para as pessoas comerem; até 20-50 milhões de libras/ano no rio Illinois (NPS, USGS NAS, ICRCC, PBS; vídeos USGS PD; ANIMAIS, formato NOVO 20/12, 28,1 s, 2026-12-24)
- cobra-arbórea-marrom (brown treesnake) de Guam caçada com ratos mortos com paracetamol (80 mg) jogados de helicóptero; chegou em navios de carga após a 2ª Guerra; 9 de 12 aves nativas da floresta sumiram; 46.200 iscas em 5 anos; cães farejadores nos aviões (USDA APHIS, USGS, NatGeo, DVIDS; vídeo 36th Wing + fotos Joint Region Marianas PD; ANIMAIS, formato NOVO 20/12, 29,2 s, 2026-12-25)
- rato-gigante-africano que fareja minas (Cricetomys, APOPO): ~9 meses de treino, sente o explosivo e ignora sucata, leve demais para disparar a mina; Ronin achou 109 minas no Camboja (Guinness 2025, NatGeo, Smithsonian; vídeo Kean et al. 2025 CC BY 4.0, treino com amostras de solo na Tanzânia; ANIMAIS, formato NOVO 20/12, 27,7 s, 2026-12-26)
- botos de Laguna (SC) que pescam com pescadores: cercam as tainhas e avisam com mergulho ou batida de cabeça/cauda a hora da tarrafa; >100 anos; quase 4x mais peixe em sincronia; sobrevivência ~13% maior (Cantor 2023 PNAS, Max Planck, FAPESP; vídeo de drone Brandl et al. 2025 CC BY 4.0 + closes ilustrativos NOAA; ANIMAIS, formato NOVO 20/12, 28,2 s, 2026-12-27)
- rêmora usada como anzol vivo para pegar tartaruga (ventosa na cabeça = nadadeira dorsal modificada; corda no rabo; Oceano Índico, relato de Sparrman 1787; quanto mais o hospedeiro avança, mais a ventosa veda; ADW, Dive Magazine, Florida Museum, NOAA; vídeos NOAA Earth Is Blue wk252/269/229/261, pesca não filmada = ilustrativas; ANIMAIS, formato NOVO 20/12, 28,5 s, 2026-12-28)
- abelhas treinadas para farejar explosivos (Los Alamos, Stealthy Insect Sensor Project): presas em tubinhos, 6 s de cheiro + água com açúcar, 4 rodadas, ~62% treinadas; mostram a língua; teste de campo em 2005 achou C4 num carro; no dia seguinte menos abelhas acertavam (OSTI 964982; vídeo LANL OSTI 1144736, uso livre com aviso; ANIMAIS, formato NOVO 20/12, 27,5 s, 2026-12-30)
- bisão que fere mais gente que o urso em Yellowstone (até 900 kg, 3x mais rápido que gente; estudo CDC/NPS 2000-2015: 25 feridos, 20 se aproximaram, 12 tirando foto, 10 jogados pro alto; rabo levantado = aviso; vídeos NPS, inclui a perseguição do "Adventure Safely"; formato NOVO 20/12, 27,7 s)
- lampreia-marinha (Petromyzon marinus), peixe-vampiro dos Grandes Lagos caçado com o próprio cheiro: ~150 dentes; feromônio do macho copiado (3kPZS) em armadilhas pegou até 50% mais fêmeas; cheiro de lampreia morta faz as vivas fugirem (USGS, GLFC; vídeo VOA Connect 2019 PD; ANIMAIS, formato NOVO 20/12, 29,0 s, 2027-01-01)

## VÍDEOS LONGOS (divulgar nos Shorts do mesmo tema)
Se o assunto do Short for do mesmo tema de um vídeo longo abaixo, a PRIMEIRA linha da descrição tem que ser:
"🎥 Vídeo completo: <título do longo> → <link>"
- Tema: oceano / fundo do mar / criaturas marinhas → "Filmaram isso no fundo do mar: 10 coisas que você nunca viu" → https://youtu.be/IMSlcE8tl_8
- Tema: animais que vivem muito / idade / longevidade → "Esse tubarão pode ter 400 anos (e não é o mais velho)" → https://youtu.be/WK_EoSqI-XM

## EVITAR
- (12/11/2026, o Thiago reclamou de NOVO) Três vídeos seguidos de ÁGUA/MAR ("água a 350 graus", "tartarugas travadas de frio", "vulcão com mangueira de lava no mar") = repetitivo e quase sem views (6 a 68). PROIBIDO por 30 dias: mar, oceano, água, vulcão submarino, lava no mar, fonte termal, tartaruga marinha.
- (12/11/2026) FILTRO "INÉDITO" OBRIGATÓRIO: só passa animal ou fenômeno que uma pessoa comum NUNCA viu e NUNCA ouviu falar. Prefira: espécies descobertas nos últimos anos, bicho bizarro FILMADO fazendo algo que parece mentira, fenômeno raro registrado em vídeo. Se o assunto é conhecido (já virou meme, aparece em todo canal de curiosidade, é matéria de escola), DESCARTE e escolha outro.
- (12/11/2026) FINAL SEM PERGUNTA BESTA: PROIBIDO terminar com "Você sabia?", "O que você acha?", "Você teria coragem?", "Comenta aí" ou qualquer pergunta. Vale MAIS que a regra do prompt sobre a última cena: a última cena (cta:true) narra o fato MAIS chocante/a virada do vídeo, em frase curta e forte. Pode, no máximo, completar com "Segue o canal pra ver o que você nunca viu." Na descrição do YouTube também não ponha pergunta.
- (12/11/2026, o Thiago reclamou: "só espaço e mar, nada da Terra") NOVO RODÍZIO, vale MAIS que o rodízio do prompt: Animais -> Terra -> Corpo Humano -> Animais -> Terra -> Oceano/Espaço (um OU outro) -> repete. ESPAÇO no máximo 1 vídeo a cada 6 e OCEANO no máximo 1 a cada 6. Motivo (views): bicho e Terra deram ~1.000 (pinguim 966, cratera sob o gelo 1.053, lulas 1.007, mosca/barata/pernilongo 900-1.100); espaço deu 86-215.
  * TERRA = coisas do planeta que a pessoa nunca viu: fenômenos (raio vulcânico, nuvem estranha, deserto que floresce, cristais gigantes, cavernas, terremoto filmado, areia que canta), lugares absurdos. ANIMAIS = bicho com comportamento que parece mentira, de preferência que o brasileiro conhece (tatu, capivara, formiga, urubu, sapo, tamanduá) ou bicho bizarro filmado.
- (07/11/2026) LULA PROIBIDA por 30 dias (saíram 3 de lula em 3 semanas e "lulas bebês no espaço" foi REPETIDO: 20/10 e 07/11). ANTES de escolher o tema, leia o HISTORICO.md INTEIRO e procure o animal/assunto pelo nome: se já saiu, é PROIBIDO, mesmo com outro título.
- (05/11/2026, o Thiago achou repetitivo e ruim) PROIBIDO por 30 dias o tipo "algo está SUMINDO / SECANDO / RECUANDO / DERRETENDO" (geleira, lago, rio, gelo, mudança do clima). Foram 4 seguidos. Volte ao que dava ~1.000 views: "parece mentira mas é real" com imagem impressionante — animal com comportamento absurdo, criatura do fundo do mar, fenômeno raro filmado (raio, explosão, vulcão), corpo humano surpreendente.
- UM VÍDEO POR EXECUÇÃO: antes do push, confira que a pasta publicar/ tem EXATAMENTE 1 .mp4 e 1 .json (em 04/11 foram 2 vídeos iguais de uma vez). Se tiver sobra de execução anterior, apague antes do commit.
- O histórico de assuntos é o HISTORICO.md (não só o feed do YouTube): vídeo que sumiu do feed foi APAGADO pelo Thiago, não está liberado para refazer.
- (05/11/2026, o Thiago apagou um vídeo por isso) PROIBIDO por 30 dias qualquer assunto de RIO, LAGO, REPRESA, DELTA ou ÁGUA DOCE: o canal fez 5 vídeos de rio/lago em 3 semanas e ficou repetitivo. Assunto já publicado sobre rio (Klamath/represas, Louisiana, rio que voltou ao mar, rio dentro do oceano, Grande Lago Salgado) NUNCA mais.
- FAMÍLIA DE ASSUNTO: antes de escolher, veja os últimos 15 títulos do HISTORICO.md e agrupe por família (ex.: rio/lago/represa = mesma família; vulcão/terremoto; buraco negro/estrela; tubarão/peixe). Se a família do seu tema aparece 2 vezes ou mais nos últimos 15, escolha outra família.
- Se o Thiago apagou um vídeo, o assunto dele está proibido para sempre (não refaça o mesmo vídeo).
- OBRIGATÓRIO: antes de escolher o tema, leia o arquivo HISTORICO.md (lista COMPLETA de todos os vídeos já feitos; o feed do YouTube só mostra os últimos 15). Proibido repetir qualquer assunto ou bicho de lá (ex.: o sifonóforo gigante saiu 2 vezes: 15/10 e 28/10).
- Assuntos banais, que a pessoa já viu na escola ou no Google
- Lendas, teorias sem prova e exageros
- Repetir o mesmo ASSUNTO com outro ângulo (ex.: 'astronauta cresce no espaço' e depois 'astronauta perde osso no espaço' = repetido). Corpo do astronauta no espaço: ESGOTADO.
- Final bagunçado: as 2 últimas cenas precisam de imagem clara e inteira (nada de tela quase preta, imagem cortada no canto, quadro todo vermelho/branco de sinal perdido, ou legenda em inglês queimada embaixo). Se não tiver imagem boa pro final, termine na imagem mais forte do vídeo.
- Números mal explicados (ex.: '33 minutos mais rápido' em vez de 'a volta ficou 33 minutos mais curta'): fale do jeito que uma pessoa leiga entende na hora.
- Mesmo personagem/lugar/bicho de um vídeo dos últimos 15 dias (astronauta, polvo, Marte, Lua...)

## PAUSAS
