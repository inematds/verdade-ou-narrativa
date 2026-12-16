# 🔎 Verdade ou Narrativa

[![Verdade ou Narrativa](guia/assets/banner.jpg)](https://inematds.github.io/verdade-ou-narrativa/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você recebeu um vídeo, um post ou uma notícia e quer saber o que ali é verdade. O Verdade ou Narrativa é um kit gratuito: um pedido pronto que você cola na sua IA, trocando só o assunto. A IA separa o assunto em afirmações e dá a cada uma um selo: ✅ comprovado, 🟡 teoria sem prova, ❌ narrativa ou ❔ não deu para conferir, sempre com a fonte. Você escolhe o jeito: a resposta na conversa (ChatGPT, Claude, Gemini) ou uma página visual feita pelo Claude Code ou pelo Codex.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/verdade-ou-narrativa/guia/**

## O pedido

Copie, troque a linha do assunto e cole na sua IA. O mesmo texto está em [pedido.md](pedido.md).

```
Quero conferir um assunto com o método "verdade ou narrativa".
Assunto: [ESCREVA AQUI: o tema, o link ou o texto que você recebeu]

Regras (o método completo está em https://github.com/inematds/verdade-ou-narrativa/blob/main/metodo.md; se não conseguir abrir, siga estas):
1. Liste as afirmações principais do assunto, até 12, cada uma com as suas palavras, sem copiar o original.
2. Dê um selo a cada uma: ✅ Comprovado (medido ou documentado), 🟡 Teoria sem prova (hipótese séria, ainda não confirmada), ❌ Narrativa (contado como fato, mas é história, opinião, exagero, ou a fonte diz o contrário) ou ❔ Não deu para conferir.
3. Cada selo precisa de fonte com link. Nunca invente fonte: sem fonte, o selo é ❔. "Sem prova" não quer dizer "falso".
4. Mostre um cartão por afirmação: o selo, a afirmação, "Por quê:" em uma frase e "Fonte:" com o link.
5. No fim, o placar (quantas de cada selo) e uma frase: o que é verdade e o que é narrativa.
6. Se tiver busca na internet, use; se não tiver, avise no começo da resposta.
Se você consegue criar arquivos no meu computador (Claude Code, Codex): baixe https://github.com/inematds/verdade-ou-narrativa, siga o PAGINA.md e me entregue também a página visual.
```

## Exemplos

- [O vídeo das 10 dimensões](https://inematds.github.io/verdade-ou-narrativa/exemplos/dez-dimensoes.html): a página visual do caso resolvido (11 afirmações: 5 ✅ e 6 ❌). A versão longa, com uma animação por dimensão, é o guia [dez-dimensoes](https://inematds.github.io/dez-dimensoes/guia/).
- [Os 10% do cérebro](https://inematds.github.io/verdade-ou-narrativa/exemplos/cerebro-10-por-cento.html): página visual feita pelo Claude Code seguindo o pedido, no teste de 16/12/2026.
- Respostas de conversa do mesmo teste: [8 copos de água](exemplos/conversa-agua.md), [10% do cérebro](exemplos/conversa-cerebro.md), [a Lua se afastando](exemplos/conversa-lua.md).

---

## Instalação técnica

Para o jeito da conversa não há nada para instalar. Para a página visual:

- **Pré-requisitos:** git, Python 3.8 ou mais novo (só a biblioteca padrão) e uma IA que cria arquivos: Claude Code (plano pago da Anthropic) ou Codex (plano pago da OpenAI). Sem eles, use o jeito da conversa.
- **Arquivos:**

| Arquivo | Para quê |
|---|---|
| `metodo.md` | As regras dos 4 selos, que o pedido manda a IA ler |
| `pedido.md` | O pedido para copiar |
| `PAGINA.md` | O passo a passo da página visual, para a IA |
| `modelo/pagina.html` | O modelo da página: a IA preenche só o bloco `<script id="dados">` (JSON); cartões, carimbos, placar e tabela se montam sozinhos, sem internet |
| `confere.py` | Confere a página: selo válido, porquê, fonte com link em todo selo menos ❔, até 12 afirmações, nada do modelo esquecido |
| `tests/test_confere.py` | 11 testes do conferidor |
| `exemplos/` | Páginas e respostas de exemplo |

- **Como funciona por dentro:** a página guarda os dados num JSON dentro do próprio HTML. O JavaScript do modelo lê esse JSON e desenha os cartões, que aparecem um por um e levam o carimbo do selo, além do placar, da barra e da tabela. Com `prefers-reduced-motion`, tudo aparece já no estado final. O conferidor lê o mesmo JSON. Ele **não** abre os links: confere a forma, e cabe a você ler a fonte.
- **Testes:**

```bash
git clone https://github.com/inematds/verdade-ou-narrativa
cd verdade-ou-narrativa
python3 -m unittest discover -s tests      # 11 testes
python3 confere.py exemplos/*.html         # ✓ nos dois exemplos
```

### Medido (16/12/2026)

Teste com o Claude pelo `claude -p`, com busca na internet:

- 3 conversas (8 copos de água, os 10% do cérebro, a Lua se afastando) e 1 página visual (os 10% de novo), somando 43 cartões, todos com selo, porquê e fonte;
- de 31 links de fonte, 24 abriram para um acesso automático; os outros 7 são de sites que bloqueiam robôs (403 ou tempo esgotado), como a Mayo Clinic e o BMJ;
- de 50 a 59 segundos por conversa e 111 segundos para a página, que passou no `confere.py` de primeira.

No teste, o link do `metodo.md` ainda dava 404, porque o repositório não estava publicado. As IAs seguiram as regras escritas no próprio pedido, que existem para esse caso.

## O processo, do início ao fim

| Passo | O que acontece | Comando | Quem faz |
|---|---|---|---|
| 1 | A pessoa copia o pedido do guia e troca o assunto | — | 🧠 você |
| 2a | Conversa: a IA responde com os cartões e o placar | — | 🤖 a IA de chat |
| 2b | Página: a IA baixa o repo e preenche `modelo/pagina.html` | `git clone https://github.com/inematds/verdade-ou-narrativa` | 🤖 Claude Code / Codex |
| 3 | A página é conferida | `python3 confere.py saida/verdade-<assunto>.html` | ⚙️ script |
| 4 | A pessoa abre a página e clica nas fontes | abrir o `.html` no navegador | 🧠 você |
| 5 | Manutenção: testes antes de mudar o modelo | `python3 -m unittest discover -s tests` | ⚙️ script |

## Três visões

- **Roadmap (entender):** o [guia](https://inematds.github.io/verdade-ou-narrativa/guia/).
- **Kit (usar):** este repositório, com o modelo, o conferidor e os testes.
- **Playbook (construir do zero):** ainda não há; o kit é pequeno o bastante para ser lido direto.

## Mais no INEMA.CLUB

Guias e kits grátis: **https://inema.club**
