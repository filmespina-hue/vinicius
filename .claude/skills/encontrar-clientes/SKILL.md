---
name: encontrar-clientes
description: Prospecção de clientes para a Pina Filmes. Pesquisa empresas de um nicho e cidade que têm boa estrutura mas comunicação audiovisual fraca, verifica cada uma no navegador, gera uma planilha de leads com a "oportunidade de filme" e, opcionalmente, cria rascunhos de e-mail e follow-ups na agenda. Use quando o usuário pedir para encontrar clientes, leads ou fazer prospecção.
---

# Encontrar clientes — Pina Filmes

## Antes de começar

1. Leia `memoria.md` (serviços, cliente ideal, tom e regras).
2. Confirme com o usuário as informações que faltarem. Pergunte **apenas** o que não foi informado:
   - **Cidade/região** da busca
   - **Nicho** (categoria de empresa)
   - **Quantidade** de empresas desejada
   - Se quer **rascunhos de e-mail + follow-up na agenda** ao final (padrão: não)

## Regras que valem o tempo todo

- **Nunca inventar dados.** O que não for confirmado fica em branco.
- Se a busca na web falhar ou for bloqueada (Google, Instagram, Facebook), use o **Claude in Chrome**.
- Não confiar só no nome da empresa para concluir que ela não tem site ou vídeo: procurar também por nomes parecidos, siglas, nome do dono e domínios diferentes.
- Priorizar empresas de ticket médio/alto, com sinais de boa estrutura (espaço físico, equipe, projetos, avaliações), mas comunicação visual abaixo do que são.
- Não incluir empresas que já tenham filme institucional/publicitário de qualidade profissional recente (a não ser como referência de concorrente).

## Etapa 1 — Levantamento

Pesquise empresas do nicho na cidade (Google, Google Maps, Instagram, sites de associações do setor). Levante pelo menos 1,5× a quantidade pedida, para sobrar margem após a verificação.

Para cada empresa, colete:

| Campo | Observação |
|---|---|
| Nome | |
| Bairro / cidade | |
| Site | URL ou "sem site" |
| Instagram | @ e nº aproximado de seguidores |
| WhatsApp / telefone | apenas contato público |
| E-mail | apenas público |
| Situação do vídeo | ex.: "sem vídeo no site", "só vídeos de celular", "reels sem direção", "vídeo institucional antigo/amador", "só fotos" |
| Sinais de estrutura | ex.: "clínica nova de alto padrão", "3 lançamentos imobiliários", "40 anos de história" |
| Concorrente que já investe em vídeo | se houver, cite |
| **Oportunidade de filme** | 1 frase: qual filme faria sentido e por quê (ex.: "documentário dos 40 anos da família fundadora") |
| Gancho para abordagem | algo específico e real para citar na mensagem |
| Confiança | alta / média / baixa |

## Etapa 2 — Verificação completa

Verifique **todas** as empresas no navegador (Claude in Chrome): site, Instagram e, se houver, YouTube/Facebook. Não pule empresas e não entregue "só as melhores" sem verificar o resto.

- Confirme a situação do vídeo olhando o conteúdo real (não suponha).
- Ajuste a **confiança**: "alta" apenas quando os dados foram conferidos diretamente.
- Remova empresas que já tenham produção audiovisual profissional forte.

## Etapa 3 — Planilha

Gere uma planilha `.xlsx` em `leads/AAAA-MM-DD_nicho_cidade.xlsx` com:

- **Aba "Leads"**: todos os campos acima, ordenados por confiança e potencial.
- **Aba "Resumo"**: totais por situação do vídeo, por bairro e os 5 leads mais fortes com justificativa.

Depois, mostre ao usuário um resumo curto: quantas empresas, quantas com confiança alta, e os 5 leads mais fortes.

## Etapa 4 — Primeiro contato (somente se o usuário pediu)

Para cada lead com e-mail e confiança alta:

1. Crie um **rascunho** no Gmail (nunca envie):
   - Assunto curto e pessoal, sem cara de spam (ex.: "Um filme sobre a história da [empresa]").
   - Corpo com **no máximo 120 palavras**, seguindo o tom do `memoria.md`: citar o gancho específico, mostrar a oportunidade (não o defeito), falar de percepção de valor e posicionamento, terminar com uma pergunta simples ("Posso te mostrar em 10 minutos como imaginamos o filme de vocês?").
   - Incluir o link do portfólio se estiver preenchido no `memoria.md`.
2. Crie um evento no Google Calendar **3 dias úteis depois, às 10h**: "Follow-up — [nome da empresa]", com o contato e a oportunidade na descrição.

Para leads sem e-mail, escreva a mensagem de WhatsApp/Instagram numa coluna "Mensagem sugerida" da planilha.

## Etapa 5 — Finalizar

- Feche as abas do navegador abertas durante a pesquisa.
- Salve um commit com a nova planilha e envie ao GitHub.
- Se surgiu algum aprendizado (nicho que rende mais, objeção comum, ajuste de tom), registre em `memoria.md`.
