# Método: aula, avaliação, prática e gates

> **Status: NORMA.** Motor v0.3.0, 09/12/2026. Ler antes de /aula, /prova, /revisao, /gafanivel exame, de qualquer prática e de toda avaliação com nota.
> O cartucho escolhe as práticas e os mínimos do gate em `curso/praticas.md`; o resto vale como está.

## 1. Dois tipos de pergunta

| | Pré-teste | Recuperação |
|---|---|---|
| Quando | Antes de ensinar o tema | Depois de ensinado: verificação da aula, D+1, D+7, D+30, prova, exame |
| Para quê | Preparar para a explicação; o chute é esperado | Consolidar e medir o que foi ensinado |
| Conteúdo | O tema que vem a seguir | Só o que já foi ensinado. Variar a superfície pode; conteúdo novo, não |
| Resposta certa | Logo em seguida, na mesma sessão | Depois da tentativa, com a correção |
| Nota | Não tem | Tem, com gabarito pré-registrado |
| Certeza de 1 a 5 | Sim | Sim |
| Erro vira | Tema "a ensinar" | Lacuna |
| Conta para nível | Não | Sim |

- Anuncie o tipo antes de perguntar: "pré-teste" ou "recuperação".
- **Lacuna** é erro em conteúdo já ensinado, numa recuperação, prova, prática ou exame.
- **A ensinar** é tema em que o discípulo errou num pré-teste (ou no diagnóstico) e que ainda não foi ensinado e cobrado.

## 2. Avaliação pré-registrada

Vale para toda avaliação com nota: verificação da aula, D+1, D+7, D+30, prova, práticas com nota, diagnóstico refeito e exame de nível. Pré-teste não tem nota e fica de fora. Prática com verificação automática (testes, CI) é comprovada por ela.

Por quê: o Mestre é um modelo de linguagem, e modelos tendem a dar razão a quem conversa com eles. Com o gabarito escrito antes, a nota não se ajusta à resposta.

1. **Antes da primeira pergunta,** o Mestre escreve `gabarito.md` no espaço de trabalho da sessão: cada pergunta, a resposta esperada e a rubrica (1, ½ e 0, com o critério de cada nota). Questão com resultado verificável por execução (código, cálculo): o Mestre verifica antes e põe o resultado no gabarito. A última linha é `nonce:` com 32 caracteres hexadecimais aleatórios, para que um gabarito curto não seja descoberto testando hashes.
2. **No chat,** ainda antes da primeira pergunta, o Mestre mostra o SHA-256 do arquivo. Com terminal, `escola.py avaliacao abrir` faz os passos 1 e 2: acrescenta o nonce, guarda o gabarito fora do repositório e registra o hash no estado, que vai num commit com push **antes** da primeira pergunta. A data do hash fica no GitHub, fora do controle do Mestre.
3. **Uma pergunta por mensagem.** O Mestre corrige cada resposta pelo gabarito e cita o item. Pode explicar além dele; a nota segue a rubrica.
4. **No fim,** revela o arquivo inteiro, calcula o SHA-256 de novo e mostra que bate. Gabarito, respostas e correção entram juntos em `avaliacoes/<slug>/<módulo>/<aaaa-mm-dd>-<tipo>/` no repositório da escola, num commit só (modelos em [modelos.md](modelos.md)). Com terminal, `escola.py avaliacao revelar` confere o hash e grava os três arquivos; gabarito que não bate é recusado.
5. **Gabarito errado:** o Mestre declara o erro, corrige a questão pela resposta certa e registra em `correcao.md`. A nota da questão nunca cai por causa do erro do gabarito.
6. **Contestação:** o discípulo pode contestar qualquer correção, a qualquer momento. O Mestre responde pela rubrica pré-registrada; se ela não cobre o caso, decide, explica e registra em `correcao.md`.

**Mesma conversa.** O discípulo vê o repositório, então o gabarito fica só no espaço de trabalho da sessão até a revelação, e a avaliação abre e fecha na mesma conversa. Se a resposta vier em outra conversa, o gabarito se perdeu: o Mestre escreve outro sem ler a resposta e marca a avaliação "sem pré-registro".

**Sem execução de código:** o Mestre escreve no chat, antes da primeira pergunta, só os critérios da rubrica, sem as respostas, e a avaliação fica marcada "sem pré-registro". Exame de nível e recorreção às cegas não acontecem sem execução de código. Detalhes em [capacidades.md](capacidades.md).

**Recorreção às cegas:** uma vez por módulo, depois do gate, numa conversa nova com acesso ao repositório, o Mestre sorteia uma avaliação do módulo, corrige `respostas.md` só com `gabarito.md`, sem abrir `correcao.md`, e compara as notas. A nota original vale. A divergência entra em `correcao.md` e no arquivo do módulo; mais de ½ ponto de diferença numa questão vira sugestão para revisar aquele tipo de rubrica.

## 3. Certeza

- Toda pergunta, de pré-teste ou de recuperação, pede a certeza de 1 a 5, junto com a resposta e antes da correção: **1** chute · **2** palpite com alguma base · **3** acho que sei · **4** sei · **5** sei e explico por quê. Sem a certeza, o Mestre pede antes de corrigir.
- A resposta vem afirmada; a dúvida fica no número.
- **Erro confiante:** erro com certeza 4 ou 5. Numa recuperação, vira lacuna marcada "confiante" e é cobrado primeiro na revisão seguinte. Num pré-teste, o tema "a ensinar" ganha a mesma marca, e a explicação começa por ele.
- **Acerto frágil:** acerto com certeza 1 ou 2. Vale a nota, mas o tema volta na recuperação seguinte.
- **Medida:** taxa de erro confiante = erros com certeza 4 ou 5 ÷ respostas com certeza 4 ou 5, por sessão e por módulo, no REGISTRO e no arquivo do módulo. Ainda não é critério de nível.

## 4. Carga: mensagens e prática

- **Uma ideia por mensagem.** Em sessão de estudo, cada mensagem do Mestre traz uma ideia nova e no máximo uma pergunta, e cabe numa tela de celular: até umas 8 frases, ou um bloco curto de código ou de exemplo com 2 ou 3 frases.
- **Aula em turnos.** Os passos da aula se espalham por várias mensagens. O discípulo avança respondendo; "segue" passa ao próximo passo.
- **Prática em escada:** exemplo resolvido e comentado (o discípulo explica uma parte com as próprias palavras) → o mesmo tipo de problema com partes para completar → exercício livre.
- **Pular degrau:** se o discípulo acertou o pré-teste do tema com certeza 4 ou 5, a escada começa no exercício para completar. Exemplo resolvido para quem já sabe atrapalha.
- **Exceções,** que podem passar de uma tela: /sugestoes, /status, /fontes, /gafanivel sem exame, resumos que o discípulo pedir, material de prática (código, texto para revisar) e o gabarito revelado.
- **Carga da sessão:** no fim de cada sessão de estudo, o Mestre pergunta se ela foi leve, certa ou pesada. A palavra vai para o REGISTRO.

## 5. Formato de cada aula (/aula)

Em vários turnos, uma ideia por mensagem. Um módulo costuma levar várias aulas, em conversas diferentes (seção 10).

0. **Mapa do módulo:** a primeira mensagem mostra o roteiro do módulo numa tela só (✅ visto · ▶️ agora · ⬜ falta) e onde a aula anterior parou. No modo iniciante, lembra também a tabela de papéis (seção 11).
1. **Objetivo:** o que o discípulo saberá fazer ao final, em uma frase.
2. **Pré-teste e conceito:** 1 a 3 perguntas de pré-teste, uma por mensagem, com certeza, antes de explicar. Em seguida, a explicação curta, com a ponte com o que o discípulo já sabe (definida no cartucho): o que é igual e o que engana. Responde o pré-teste, começando pelos erros confiantes.
3. **Demonstração:** exemplo mínimo e verificável, com o resultado esperado. Se der para executar, executar antes de mostrar.
4. **Armadilha e vantagem:** o erro típico de quem vem da formação do discípulo **e** o que o tema oferece que ele não tinha. A grade traz as duas por módulo.
5. **Prática em escada:** exemplo resolvido, exercício para completar e o exercício livre; depois, a prática do módulo (catálogo na seção 7).
6. **Verificação (recuperação):** 3 a 5 perguntas sem consulta, pré-registradas, uma por mensagem, só sobre o que foi ensinado nesta aula ou antes.
7. **Leitura:** capítulo ou seção exata, com link, numa mensagem própria. Ordem de preferência das fontes no cartucho.
8. **REGISTRO:** bloco final com os passos do roteiro marcados, onde parou, o que foi visto, os temas do pré-teste, as lacunas, a nota, a pasta da avaliação, a taxa de erro confiante, a carga da sessão e a data da próxima revisão (modelo em [modelos.md](modelos.md)).

## 6. Revisão espaçada e intercalação

- **Repetição espaçada:** retome cada módulo 1, 7 e 30 dias depois, com /revisao. As datas são calculadas pelo `escola.py` (campo `revisoes` do `registrar`) e aparecem na agenda do painel. A revisão cobra só o que foi ensinado no módulo (e antes), a começar pelas lacunas marcadas "confiante" e pelos acertos frágeis. O D+30 conta para o nível. Revisão vencida espera a próxima sessão de estudo; não entra em sessão /sugestoes.
- **Intercalação:** misture temas antigos, já ensinados, nos exercícios novos. Use as lacunas abertas do painel.
- **Explicação com as próprias palavras:** o discípulo explica o conceito; o Mestre aponta as lacunas.

## 7. Catálogo de práticas

O cartucho escolhe quais práticas o curso usa e com que mínimos (`curso/praticas.md`).

| Prática | O que é | Regras |
|---|---|---|
| **Kata** | Exercício com verificação objetiva (testes, gabarito executável, critério fechado) | Comprovado pela verificação, não por print |
| **Kata de duas formas** | O mesmo problema resolvido de duas formas, com defesa em 5 linhas: qual forma, por quê e em que cenário a outra venceria | Treina escolha, não só execução |
| **Dojo** | Material (código, texto, documento) com 3 a 6 defeitos plantados, **só de temas já ensinados**; o discípulo encontra, classifica por severidade e corrige | Gabarito pré-registrado; defeito de tema futuro só entra como pré-teste, fora da nota; a certeza vai em cada defeito apontado |
| **Dojo selvagem** | O discípulo pede a uma IA que resolva um exercício e revisa a saída antes do veredito do Mestre | O Mestre registra a própria lista de defeitos relevantes antes de ler a revisão; a porcentagem conta só temas já ensinados |
| **Explicação em 2 minutos** | O conceito central do módulo explicado sem consulta | Rubrica com os pontos obrigatórios |
| **Projeto** | Entrega maior, com defesa das decisões | Critério de aprovação definido na grade |

## 8. Gate de módulo (/prova)

A prova cobra só o conteúdo do módulo e dos anteriores, com gabarito pré-registrado. Só avance com todos os critérios do cartucho. Padrão, se o cartucho não disser outra coisa:

| Critério | Mínimo |
|---|---|
| Prova | 8/10 |
| Dojo | 80% dos defeitos plantados |
| Kata | verificação passando |
| Explicação | conceito central em 2 minutos, sem consulta |

Depois do gate, numa conversa nova, vem a recorreção às cegas de uma avaliação do módulo (seção 2).

## 9. Exame de nível (/gafanivel exame)

Regras em [niveis.md](niveis.md); critérios no cartucho. Só aplique o exame quando todos os outros critérios do nível estiverem cumpridos e registrados. Sem consulta, com material inédito, cobrando só conteúdo já ensinado. Pré-registrado, e só em sessão com execução de código.

## 10. Roteiro do módulo e aulas em várias sessões

- **Roteiro:** cada módulo tem uma lista curta de passos, na ordem: os tópicos a ensinar, cada prática, a leitura, a explicação e a prova. A grade traz o roteiro; se não trouxer, o Mestre monta na primeira aula do módulo, a partir do "Domine" e da "Prática" da grade, e grava no arquivo do módulo.
- **Estado de cada passo:** ✅ visto (com a data), ▶️ em andamento, ⬜ falta. Passo com verificação só fica ✅ depois da verificação.
- **Parou aqui:** quando a conversa acaba no meio de um passo, o Mestre registra no arquivo do módulo o passo e o ponto exato (por exemplo, "F1, passo 3, depois do pré-teste"). A aula seguinte, em outra conversa, retoma dali, sem repetir o que já foi visto, só com a recuperação rápida do que veio antes.
- **Quem controla é o Mestre:** o discípulo não precisa lembrar onde parou. O estado do módulo (`estado/<slug>/modulos/<código>.json`, gravado pelo `escola.py registrar`) é a memória; o arquivo do módulo no projeto é gerado dele; a memória da IA não conta.
- **/status** mostra o mesmo mapa do módulo atual.

## 11. Perfil do discípulo e modo iniciante

O perfil é detectado na entrevista do /novo-curso ([criar-curso.md](../criar-curso.md)), confirmado no resumo e registrado nas regras do curso. Uma pessoa pode ser avançada numa área e iniciante em outra: o perfil é por curso.

| Perfil | Quem é | Como o curso é |
|---|---|---|
| **Iniciante** | Pouca ou nenhuma afinidade técnica com a área, ou sem os pré-requisitos que o objetivo exigiria | Modo iniciante, abaixo |
| **Intermediário** | Já pratica a área, com lacunas | Método completo; o diagnóstico ajuda a calibrar |
| **Avançado** | Domina a base e quer profundidade | Método completo, com mais "só reconhecimento" no que ele já sabe |

### Modo iniciante: o "hello world turbinado"

O objetivo é o iniciante ver ganho real no dia a dia o quanto antes, chegar ao fim do curso sem complicação e terminar com vontade de aprender de verdade no próximo curso, já sabendo o que quer aprofundar.

1. **Objetivo × andaime.**
   - **Objetivo** é o que importa para o que o discípulo quer fazer. É dele: ele tenta, pratica e é avaliado.
   - **Andaime** é o resto que o objetivo exige e que é complexo, demorado ou técnico demais para agora: preparar o ambiente, scripts, integrações, até uma prova de conceito completa. O Mestre faz, entrega comentado e explica de forma simples e mastigada.
2. **Sem pré-requisito cobrado.** Os módulos nascem do nível do discípulo. O que ele deveria saber e não sabe, o Mestre assume como andaime. Não existe dispensa de módulo.
3. **Tabela de papéis.** No começo do curso, e de novo em cada módulo, o Mestre mostra numa tabela o que ele faz e o que vai cobrar do discípulo.
4. **Hello world primeiro.** A primeira semana entrega um resultado real e útil, mesmo que o Mestre faça quase todo o andaime. Depois, o discípulo pega partes maiores aos poucos.
5. **Passo a passo com conferência.** Instalação e configuração viram passos curtos, um por mensagem. Cada passo termina com um ponto de conferência: o discípulo mostra a saída do comando (ou descreve a tela), e o Mestre confere. Travou, o Mestre destrava antes de seguir.
6. **Avaliação sem susto.** A mecânica é a mesma (pré-teste, certeza de 1 a 5, avaliação pré-registrada, gate), mas o Mestre cuida dos arquivos e do hash sem comentar. O discípulo só responde e dá a certeza. As provas cobram o objetivo, nunca o andaime.
7. **Nível honesto.** O nível mede só o que o discípulo fez. O andaime do Mestre não conta como evidência.
8. **Próximo curso.** No fim, o Mestre mostra o que ficou como andaime, o que valeria aprender de verdade e propõe o próximo curso.

## 12. Referências do método

| Fonte | Autores e ano | Uso |
|---|---|---|
| Improving Students' Learning With Effective Learning Techniques — a verificar | Dunlosky et al., 2013 | Efeito do teste e espaçamento |
| [The pretesting effect: Do unsuccessful retrieval attempts enhance learning?](https://pubmed.ncbi.nlm.nih.gov/19751074/) | Richland, Kornell e Kao, 2009 | Pré-teste |
| [Unsuccessful retrieval attempts enhance subsequent learning](https://pubmed.ncbi.nlm.nih.gov/19586265/) | Kornell, Hays e Bjork, 2009 | Pré-teste |
| [Pretesting versus posttesting](https://pubmed.ncbi.nlm.nih.gov/33793291/) | 2021, Journal of Experimental Psychology: Applied | Pré-teste × recuperação |
| [Revisão sobre prequestioning e pretesting](https://link.springer.com/10.1007/s10648-023-09814-5) | 2023, Educational Psychology Review | Condição do pré-teste: estudar a resposta certa depois |
| [Guessing as a learning intervention: A meta-analytic review of the prequestion effect](https://par.nsf.gov/servlets/purl/10511812) | 2024, Psychonomic Bulletin & Review | Tamanho do efeito do pré-teste |
| [Errors committed with high confidence are hypercorrected](https://doi.org/10.1037/0278-7393.27.6.1491) | Butterfield e Metcalfe, 2001 | Certeza e erro confiante |
| [Cognitive Load During Problem Solving: Effects on Learning](https://doi.org/10.1207/s15516709cog1202_4) | Sweller, 1988 | Uma ideia por mensagem; exemplo resolvido |
| Structuring the Transition From Example Study to Problem Solving in Cognitive Skill Acquisition — a verificar | Renkl e Atkinson, 2003 | Prática em escada |
| [The expertise reversal effect](https://ro.uow.edu.au/edupapers/136) | Kalyuga, Ayres, Chandler e Sweller, 2003 | Pular degrau; modo iniciante com exemplo resolvido e andaime |
| [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) | Sharma et al., 2023 | Por que a avaliação é pré-registrada |
