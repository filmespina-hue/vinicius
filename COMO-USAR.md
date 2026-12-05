# Como usar — Prospecção Pina Filmes

## 1. Preencha o `memoria.md`

Procure os campos **[PREENCHER]** e complete:

- Cidade/região de atuação
- Investimento de cada serviço
- Link do portfólio/reel

## 2. Abra a pasta no Claude

No app do Claude (aba Code) ou no Claude Code: **Open folder** → selecione esta pasta.
O Claude lê o `CLAUDE.md` automaticamente e já conhece a skill.

Recomendado: instalar a extensão **Claude in Chrome** e conectar **Gmail** e **Google Calendar** (Configurações → Conectores/Plugins).

## 3. Rode a prospecção

Digite `/encontrar-clientes`, aperte **Tab** e escreva o pedido. Exemplos:

```
/encontrar-clientes 15 construtoras em [cidade] com comunicação visual fraca
```

```
/encontrar-clientes 10 clínicas de odontologia estética em [cidade], com rascunhos de e-mail e follow-up na agenda
```

Se faltar alguma informação (cidade, nicho, quantidade), a skill pergunta.

> A pesquisa com verificação completa pode levar de 20 a 60 minutos, dependendo da quantidade.

## 4. Revise antes de enviar

- Os e-mails ficam como **rascunho** no Gmail — leia, ajuste e envie você mesmo.
- Os follow-ups aparecem na agenda 3 dias úteis depois, às 10h.

---

## Sem Claude Code? Use no chat comum

Crie um **Projeto** no Claude, cole o conteúdo do `memoria.md` nas instruções do projeto e use este prompt:

```
Faça uma pesquisa completa de [NICHO] em [CIDADE] que tenham boa estrutura,
mas comunicação audiovisual fraca (sem vídeo no site, só vídeos de celular,
reels sem direção, vídeo institucional antigo ou amador).

Confirme com certeza a situação de cada empresa, procurando também por nomes
parecidos, siglas e domínios diferentes. Nunca invente dados: o que não
encontrar, deixe em branco.

Para cada empresa quero: nome, bairro, site, Instagram (com seguidores),
WhatsApp, e-mail, situação do vídeo, sinais de estrutura, concorrente que já
investe em vídeo, oportunidade de filme (1 frase), gancho para abordagem e
nível de confiança (alta/média/baixa).

Se a busca normal falhar, use o Claude in Chrome. Verifique TODAS no
navegador antes de entregar.

Resultado esperado: uma planilha com esses dados e um resumo com os 5 leads
mais fortes. Quero [QUANTIDADE] empresas com confiança alta.
```
