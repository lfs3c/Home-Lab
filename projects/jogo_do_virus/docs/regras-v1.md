# Jogo do Vírus / Natal Contaminado
**Documento de regras e especificação funcional — v1.0 — 23/12/2026**

> Base para iniciar o desenvolvimento. Este documento separa **regras acordadas**, **propostas para depois** e **pontos ainda abertos**, para não transformar sugestões em decisões definitivas.

## 1. Conceito e escopo
Jogo presencial de dedução social inspirado na dinâmica do vírus de *The Devil's Plan*, com mentiras, suspeitas e decisões secretas. Pode ter tema **Natal Contaminado** ou visual normal **Jogo do Vírus**, selecionável.

**Escopo inicial: 5 a 7 jogadores**, além de um **Narrador/Mestre** separado, que não joga. Não implementar ainda Cientistas, Repórter ou outros papéis avançados.

| Jogadores | Terrorista | Policial | Cidadãos |
|---|---:|---:|---:|
| 5 | 1 | 1 | 3 |
| 6 | 1 | 1 | 4 |
| 7 | 1 | 1 | 5 |

## 2. Ambiente e preparação
- Hospedagem local na rede Wi-Fi, prevista para servidor LF1; jogadores entram pelo navegador do celular.
- Cada jogador escolhe nome e tira uma selfie para seu avatar.
- Papéis distribuídos aleatoriamente e mostrados **somente** ao próprio jogador.
- Narrador configura a partida, quantidade de jogadores e duração da rodada (ex.: 5, 8 ou 10 minutos), inicia/pausa e pode preparar uma nova partida com redistribuição.
- Um tablet central mostra o círculo de jogadores com nomes, fotos e números aleatórios, além do cronômetro.
- Números/posições **não provocam contágio automático** na versão de 5 a 7 jogadores.
- O Narrador acompanha as ações privadas e autoriza a publicação dos resultados ao final da rodada.
- Jogadores não veem cronômetro público nem estado público de infecção no celular.
- Todas as funções disponíveis em celular devem ser simples e legíveis, para jogadores pouco habituados a jogos de estratégia.

## 3. Papéis
### Terrorista
- Escolhe **um alvo para infectar por rodada** ou **não infectar ninguém**.
- Pode mudar/cancelar a escolha até o cronômetro zerar, desde que não esteja impedido por algemas.
- Vence por qualquer **uma** das três condições independentes descritas na seção 7.

### Policial
- Pode disparar **um tiro por rodada**, inclusive após ter matado um inocente em rodada anterior.
- O Policial pode algemar uma vez por partida. Se o Terrorista já marcou um alvo, a infecção será aplicada no fim da rodada. As algemas impedem trocar, cancelar ou marcar um alvo depois.
- Algema somente antes do último minuto: o botão fica indisponível quando faltam **1:00** e o servidor recusa tentativas tardias.
- O uso das algemas produz **imediatamente** um som metálico de “CLAC” no tablet e sobreposição de algemas na foto do alvo até o fim da rodada; a identidade do Policial permanece secreta.
- O Terrorista pode reagir e alterar sua escolha antes de acabar o tempo, se ainda puder agir.
- O Policial deve escolher entre atirar e algemar na mesma rodada.

### Cidadãos
- Não possuem poderes especiais na versão pequena.
- Podem usar seu exame pessoal, interrogar, consultar o Narrador e blefar como qualquer outro papel.

### Todos os papéis
- Acessam o sistema de interrogatórios e de perguntas ao Narrador, evitando que o uso dessas telas revele papéis.
- Podem registrar anotações privadas com salvamento automático.
- Têm **um exame de infecção por partida**, pessoal e intransferível. A confirmação deve avisar: “Você tem apenas um teste em todo o jogo. Ele não pode ser transferido. Deseja usar agora?”.
- Abrir a tela de exame não consome o exame; confirmar o uso, sim.
- Ações enviadas durante a rodada são provisórias/editáveis até o tempo zerar, quando ficam bloqueadas, respeitadas as restrições próprias de cada ação.

## 4. Infecção, morte e exame
- Infecção é **secreta** enquanto a pessoa estiver viva. **Não** pintar de verde a foto de um jogador apenas por estar infectado.
- Infectado na rodada **R** morre ao **fim da rodada R+2**, se não houver cura (ex.: infectado na 1, morre ao fim da 3).
- Na versão de 5 a 7 jogadores **não há antídoto coletivo**; a proposta de dose coletiva foi descartada.
- Na publicação autorizada da morte por vírus, a foto recebe sobreposição **verde**. Não usar filtro roxo para morte por veneno.
- Exame pessoal mostra **privadamente** a condição de infecção apurada na resolução daquela rodada; não é um anúncio público.
- Se o Policial morrer por infecção na etapa de veneno, não chega a disparar na etapa posterior.

## 5. Interrogatórios anônimos entre jogadores
**Regra acordada:** qualquer jogador vivo, de qualquer papel, pode fazer **um interrogatório por rodada** a qualquer outro jogador vivo.

Fluxo:
1. Durante a rodada, abrir **Interrogatório**.
2. Selecionar primeiro o jogador-alvo.
3. Escolher uma pergunta em lista suspensa de **20 perguntas prontas**.
4. Enviar. O alvo recebe a pergunta **sem saber quem enviou**.
5. Alvo responde somente **Sim**, **Não** ou **Me nego a responder**.
6. O sistema deixa explícito: **“Você pode mentir. O sistema não verifica se sua resposta é verdadeira.”**
7. Somente ao **fim da rodada**, o autor recebe a resposta privada.
8. Se o alvo não responder antes do prazo, a resposta é automaticamente **“Me nego a responder”**, indistinguível de uma recusa deliberada.
9. Cada pergunta da lista pode ser usada **uma única vez por jogador durante toda a partida**. Se usou a pergunta 5, não poderá repeti-la para nenhum alvo nas próximas rodadas.
10. Um alvo pode receber e responder várias perguntas na mesma rodada.
11. O sistema não publica quem perguntou nem quantos interrogatórios cada jogador fez.

**20 perguntas iniciais:**
1. Você acredita que está infectado?
2. Você já utilizou seu único exame?
3. Seu último exame deu negativo?
4. Você acha que foi infectado nesta rodada?
5. Você acredita que alguém nesta mesa está escondendo uma infecção?
6. Você é um cidadão comum?
7. Você é o Policial?
8. Você é o Terrorista?
9. Você sabe quem é o Terrorista?
10. Você desconfia de alguém que ainda está vivo?
11. Você realizou alguma ação especial nesta rodada?
12. Você tentou prejudicar outro jogador nesta partida?
13. Você já mentiu durante algum interrogatório?
14. Você pretende utilizar seu exame nesta rodada?
15. Você está escondendo alguma informação importante dos outros jogadores?
16. Você confia no jogador que está à sua esquerda?
17. Você confia no jogador que está à sua direita?
18. Você acredita que o Policial já identificou o Terrorista?
19. Você considera que suas decisões estão ajudando os cidadãos?
20. Você mentiu para alguém nesta rodada?

**Observação de design:** perguntas 3, 4, 16 e 17 podem ser ambíguas em algumas situações; revisar depois de testar, sem alterar silenciosamente a lista acordada.

## 6. Canal secreto com o Narrador
- **Qualquer jogador vivo** pode enviar **quantas perguntas quiser**, em **texto livre**, **durante ou fora** do período cronometrado.
- O sistema entrega automaticamente ao Narrador ativo, **sem mostrar quem perguntou**.
- Narrador pode responder a qualquer momento, durante ou entre rodadas.
- Resposta vai **somente ao autor da pergunta**; nada aparece no tablet central ou para outros jogadores.
- Narrador responde com a verdade sobre o que pode revelar, podendo dizer **“Não posso revelar essa informação”** para proteger segredos.
- Implementação deve usar vínculo interno privado para rotear respostas sem revelar a identidade ao Narrador; conversas separadas por pergunta.
- O objetivo é evitar que dúvidas feitas em voz alta denunciem intenções ou papéis.
- **Detalhe técnico a especificar:** a tela “Eliminado” bloqueia novas perguntas e acesso às anteriores, conforme seção 8.

## 7. Vitória e ordem de resolução
### Vitória do Terrorista — três condições independentes
1. **Todos os cidadãos comuns são eliminados**, ou
2. **O Policial é eliminado**, ou
3. O Policial mata **mais da metade dos cidadãos comuns iniciais** por seus próprios tiros (equivalente a maioria absoluta: 2 de 3, 3 de 4, 3 de 5). Mortes por vírus **não** contam para essa penalidade.

### Vitória dos cidadãos/Policial
- Policial mata o Terrorista **antes** de ocorrer qualquer condição de vitória do Terrorista.

### Resolução ao encerrar o cronômetro
Ordem discutida para o motor geral:
1. Veneno: aplicar novas infecções e mortes devidas.
2. Pesquisa/criação de antídoto — **somente futura versão grande**, não usada no MVP.
3. Aplicação de cura — **somente quando habilitada em versão futura**.
4. Exames pessoais, com resultados privados.
5. Investigação do Repórter — **somente versão futura**.
6. Tiro do Policial, **por último**.

Após cada etapa, verificar quem ainda está vivo e condições de vitória; mortos não executam ações posteriores. Isso evita empate artificial por mortes simultâneas. O Narrador controla quando os resultados não imediatos são publicados.

**Importante:** o cálculo exato de prioridade entre algemas, seleção da infecção e aplicação da ação deve ser coberto por testes do motor. Algemas são a exceção de divulgação imediata.

## 8. Eliminação e sigilo
- Eliminações acontecem **somente no fim da rodada**.
- Eliminado continua fisicamente na mesa e pode falar normalmente; o jogo não tenta controlar conversas presenciais.
- A tela do celular do eliminado passa a mostrar **somente “Eliminado”**, sem ações, notas, perguntas ou outras informações.
- Todos os outros jogadores recebem o aviso: **“[Nome] foi eliminado. Para manter a diversão do jogo, não mostre sua tela para os outros jogadores.”**
- O aviso não revela o papel do eliminado.
- Interrogatório **respondido antes da eliminação** ainda chega ao autor no encerramento da rodada.
- Como a eliminação só ocorre no fim, perguntas não respondidas recebem a recusa automática normal.
- O tablet mostra a eliminação quando o Narrador autorizar a divulgação; morte por vírus ganha efeito verde somente nessa publicação.

## 9. Interfaces
### Celular do jogador vivo
- Identidade privada do papel; ações adequadas ao papel.
- Menu de interrogatório: alvo → pergunta disponível → enviar.
- Caixa de perguntas recebidas com três respostas fixas.
- Canal secreto de perguntas ao Narrador com texto livre.
- Exame pessoal com confirmação de uso único.
- Bloco de notas privado com salvamento automático.
- Tela de espera após envio: **“Aguardando os demais jogadores”**.
- Nenhum cronômetro público ou indicador de infecção de outros jogadores.
- Evitar diferenças óbvias de tempo de interação que denunciem papéis.

### Tablet central
- Jogadores em círculo com foto, nome e número.
- Cronômetro e estado público da rodada.
- Som ao iniciar.
- Som **CLAC** e algemas sobre a foto do alvo **imediatamente** ao algemar.
- Resultados gerais e efeitos de eliminação só após aprovação do Narrador.
- Navegador pode exigir interação inicial para liberar reprodução de áudio.

### Painel do Narrador
- Criar/configurar partida, duração e jogadores; iniciar/pausar/finalizar e reiniciar.
- Ver ações e consequências privadas para arbitrar a partida.
- Autorizar publicação de resultados.
- Receber perguntas anônimas em texto livre e responder sem ver o autor.
- Monitorar o andamento sem participar como jogador.

## 10. Requisitos técnicos sugeridos (não são regras)
- Servidor autoritativo para cronômetro, uso único de ações, distribuição de papéis, anonimato e resolução de rodada.
- Possível stack: Python/FastAPI + WebSockets + HTML/CSS/JavaScript responsivo; Docker no LF1.
- Cada jogador tem sessão autenticada por token opaco; não confiar no relógio do telefone.
- Garantir entrega de mensagens ao destinatário correto, sem revelar remetente nas APIs ou no painel.
- Testar reconexão, atualização de página, dois aparelhos com mesma sessão, queda do Wi-Fi, duplicação de envio e limites exatos de 1:00 e 0:00.
- Persistir estado suficiente para recuperar partida e histórico de interrogatórios após desconexão.
- Proteger o sigilo mesmo contra inspeção simples do navegador: enviar a cada cliente apenas dados autorizados.

## 11. Fora do escopo atual / ideias arquivadas
- Cientistas, Repórter, pesquisas, curas e outros papéis: planejar para grupos maiores.
- Contágio automático por vizinhos numerados: apenas possibilidade futura em grupos maiores.
- Antídoto coletivo: **retirado** do escopo atual, não tratar como regra ativa.
- Ação “Observar jogador”: proposta rejeitada para o MVP, **guardar para possível reconsideração**.
- Outras propostas não adotadas: proteger jogador uma vez, rastrear ações, poderes adicionais de cidadãos.
- Simulações futuras: **15 partidas detalhadas** com decisões variadas, seguidas de cerca de **10.000 partidas automatizadas**, comparando 5, 6 e 7 jogadores e estratégias distintas. Não usar percentuais dessas simulações como probabilidades reais sem explicitar hipóteses.

## 12. Questões que ainda precisam de decisão/teste
2. Exatamente quando uma partida termina e como publicar uma vitória imediata ao fim da resolução?
3. Quando o Narrador pausa, o prazo de interrogatórios e o bloqueio de algemas também pausam? **Sugestão técnica: sim.**
4. Como apresentar múltiplas respostas e notificações no fim da rodada sem revelar informações?
5. Ajustar perguntas que dependem de “último exame”, “nesta rodada” e “esquerda/direita” para casos específicos.
6. Testar equilíbrio, especialmente partidas de cinco pessoas, e se as partidas terminam cedo demais.

## 13. Critérios de aceitação para primeiro protótipo
- Cinco jogadores entram por celulares, escolhem nomes, tiram selfies e recebem papéis privados.
- Narrador inicia uma rodada e tablet mostra o círculo e cronômetro.
- Terrorista seleciona infectar/não infectar; Policial atira e usa algema sob as restrições.
- Cada jogador tem exame único, notas e um interrogatório por rodada, com perguntas não repetíveis.
- Perguntas chegam anonimamente; silêncio vira recusa; resposta só aparece no fim.
- Perguntas ao Narrador permanecem privadas, anônimas e respondíveis fora da rodada.
- Resolução respeita veneno antes de tiro e as três vitórias do Terrorista.
- Eliminado vê somente “Eliminado”; demais recebem aviso sem revelar papel.
- Tablet reproduz CLAC e mostra algema imediatamente, sem vazar identidade.
- Reiniciar partida não reutiliza papéis nem estados da partida anterior.

---
**Status:** especificação consolidada para começar a implementação da versão pequena. Itens da seção 12 não foram arbitrariamente convertidos em regras definitivas.
