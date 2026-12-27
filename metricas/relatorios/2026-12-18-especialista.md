# Análise do especialista · semana de 18 a 24/12

## Diagnóstico em uma frase
O alcance caiu pela **2ª semana** (**49.243**, -28%), mas o CTA novo já mexeu num número: **46 comentários**, contra 8. O que ainda não se vê é a venda: **zero vendas com UTM do Instagram** desde que o feed passou a mandar para o direct, e hoje não dá para saber se o link do robô leva essa UTM.

## O que deu certo e por quê
- **Comentários: 46 (+475%).** O reel da boia com faixa verde teve **21 comentários**, o maior número num reel desde 16/11. É o "Comente ARRAIS" funcionando como gatilho de conversa.
- **Atracar com vento começou forte: 4.645 em 1 dia** (1,95× a mediana de 30 dias, 2.383), 47 salvamentos, 24 envios. Erro de quem tem lancha, com consequência, como o fundeio (16.882) e a ré (15.931).
- **Balizamento segurou mais:** bola preta **40%** de retenção (fechou 7 dias com 3.001) e boia com faixa verde **37%**.
- **Post de enjoo: 956**, o melhor dos últimos 6 posts.
- **Seguidores: 23.763** (+321 na semana).

## O que deu errado e por quê
- **Alcance 49.243 (-28%), visitas 562 (-17%), salvamentos 263 (-29%).** A véspera de Natal (6.737) ficou perto da média dos outros dias (7.084): parece que o feriado não explica toda a queda.
- **Vendas do Instagram: 1, contra 6.** De 21 a 24/12, nenhuma com UTM do Instagram. Pode ser queda real ou venda do direct sem UTM: **precisa conferir o link do robô**.
- **Cliques: 56 de 200** (-21%), taxa visita → clique de **10,0%**, a menor das 6 semanas. Esperado: o feed não manda mais para a bio, então essa meta deixou de medir o feed.
- **Stories com "Responda ARRAIS": 8 stories, zero respostas.** Mediana dos stories: **92** (4ª queda seguida).
- **Motor não pega: 1.358 em 3 dias** e 28% de retenção, o mais fraco. Saiu na terça às 14h02, fora do dia.
- **Carrossel às 12h: 543** em 3 dias. Uma peça só; o carrossel está baixo nos dois horários desde 30/11.
- **Reel por fora do publicador** (sáb 19/12 20h30): 372 contas, sem fila e sem auditor.

## Testes
- **Teste E (gancho curto): aberto.** Atracar 4.645 (1 dia) e boia com faixa verde 2.888 (4 dias) ficaram acima do par da semana anterior (1.985 e 3.309 em 1 e 2 dias; veleiro 1.887 em 3); o motor ficou abaixo. Fecha na sexta 01/01, com 7 dias de cada.
- **Nenhum teste novo** nos reels: os 4 da próxima semana seguem com o gancho curto.

## Decisões para a semana de 28/12 a 03/01
1. **Segunda 13h30, boia amarela com um X em cima: o que ela marca?** (marca especial). Base: balizamento é o tema nº 1 (97.696, 20.537); boia com faixa verde 2.888 com 21 comentários.
2. **Terça 12h, carrossel: bochecha, través e alheta.** Base: través (23/11) 3.150, o maior carrossel desde então.
3. **Terça 13h30, fundeado à noite pra ver os fogos: que luz você acende?** (RIPEAM, Regra 30). Base: luzes de roda a roda 7.598 (3,2×).
4. **Quarta 13h, post: 8 pessoas na virada, quantos coletes?** (NORMAM-211). Base: enjoo 956, o melhor dos posts.
5. **Quinta 13h, tirou a Arrais-Amador: pode pilotar jet ski?** (Motonauta). Base: "Já pode ir pro mar aberto?" 7.209 (3,0×).
6. **Sexta 13h30, dois cones base com base: passa por onde?** (cardinal Leste). Base: a cardinal repetida depois de 3 semanas fez 20.537 (8,6×).
7. **Sábado 12h, carrossel: neblina, o apito de cada um** (RIPEAM, Regra 35). Base: apitos (07/12) 1.935, 31 salvamentos.
8. **Stories:** 8h quiz, 9h macete, 18h resposta; CTA 20h (seg, qua, sex, dom) e oferta 21h (ter, qui, sáb). Um por horário.

## Para você decidir
- **Link do robô com UTM:** pedir ao Dev para conferir se o link que o Kommo manda leva `utm_source=instagram`. Sem isso, não dá para medir a venda do "Comente ARRAIS".
- **Teste de stories por 1 semana:** a oferta das 21h volta para o adesivo de link (a versão está pronta no pacote); resposta e CTA ficam com ARRAIS.
- **Metas de janeiro:** as duas vencem em 31/12. Proposta: trocar "200 cliques na bio" por "comentários ARRAIS e conversas do robô por semana".
- **Ainda pendentes:** troca do post único (6 posts entre 537 e 956); carrossel às 12h como regra; reel só avaliado com 7 dias.
- **Reel de 19/12 20h30:** foi postado por fora de propósito?

## Auditoria
- **Conteúdo:** as peças da semana de 28/12 passaram pelo Auditor Normativo; os pareceres estão no pacote `04-Entregas/_Para-Aprovar/2026-12-25-semana-2026-12-28.md` do cofre.
- **Processo:** 1 reel fora do publicador; motor e atracar trocaram de dia; stories de 19 e 20/12 fora da hora ou em dupla.
- **Métricas:** a nota das 8h não foi gerada pela 4ª sexta seguida; o sincronizar falhou por rede e os dados foram lidos do repositório local (sem envio). Seguidores novos de 24/12 vieram zerados (atraso). O reel de 03/12 não é atualizado desde 03/12 16:40.
- **Feriados:** os reels de 24/12, 25/12, 31/12 e 01/01 não entram na conta de teste se a conta toda cair nesses dias.
- **Risco:** a semana nova só sai depois do Aprovar no app.
