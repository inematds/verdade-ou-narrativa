# 🔎 Verdade ou Narrativa — Truth or Narrative

[![Verdade ou Narrativa — Truth or Narrative](guia/assets/banner-en.jpg)](https://inematds.github.io/verdade-ou-narrativa/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You received a video, a post, or a news story and want to know which parts are true. Truth or Narrative is a free kit with a ready-to-use prompt. Just change the topic and paste the prompt into your AI tool. The AI breaks the topic down into claims and gives each one a label and a source. The labels are ✅ Verified, 🟡 Unproven theory, ❌ Narrative, and ❔ Couldn’t verify. You can get the answer in chat (ChatGPT, Claude, or Gemini) or as a visual page built by Claude Code or Codex.

## 📖 User guide

Full guide with a landing page and step-by-step instructions at **https://inematds.github.io/verdade-ou-narrativa/guia/en/**

## The prompt

Copy the prompt, replace the topic line, and paste it into your AI tool. The same text is in [pedido.en.md](pedido.en.md).

```
I want to check a topic using the "truth or narrative" method.
Topic: [WRITE HERE: the topic, link, or text you received]

Rules (the full method is at https://github.com/inematds/verdade-ou-narrativa/blob/main/metodo.en.md. If you can't open it, follow these rules):
1. List up to 12 main claims about the topic. Put each claim in your own words without copying the original.
2. Give each claim a label: ✅ Verified (measured or documented), 🟡 Unproven theory (a serious hypothesis that has yet to be confirmed), ❌ Narrative (presented as fact when it is a story, opinion, or exaggeration, or when the source contradicts it), or ❔ Couldn’t verify.
3. Each label needs a source link. Never make up a source. If you have no source, use ❔. "Unproven" does not mean "false".
4. Show one card per claim with the label, the claim, "Why:" followed by a one-sentence explanation, and "Source:" followed by the link.
5. At the end, give the tally for each label and one sentence explaining what is true and what is narrative.
6. If you can search the web, do so. If you can't, say so at the start of your response.
6b. Respond in English.
If you can create files on my computer (Claude Code, Codex), download https://github.com/inematds/verdade-ou-narrativa, follow the instructions in PAGINA.md, and give me the visual page as well.
```

## Examples

- The [video about the 10 dimensions](https://inematds.github.io/verdade-ou-narrativa/exemplos/dez-dimensoes.html) (in Portuguese) has a visual page with results for 11 claims (5 ✅ and 6 ❌). The longer version, with one animation per dimension, is in the [dez-dimensoes guide](https://inematds.github.io/dez-dimensoes/guia/) (in Portuguese).
- Claude Code followed the prompt to build the visual page for [10% of the brain](https://inematds.github.io/verdade-ou-narrativa/exemplos/cerebro-10-por-cento.html) (in Portuguese) in the December 16, 2026 test.
- Chat responses from the same test include [8 glasses of water](exemplos/conversa-agua.md) (in Portuguese), [10% of the brain](exemplos/conversa-cerebro.md) (in Portuguese), and [the Moon moving away](exemplos/conversa-lua.md) (in Portuguese).

## How much it costs

The guide and the kit are free. For the chat, the free version of ChatGPT, Claude, or Gemini works. Only the visual page requires Claude Code or Codex, which use a paid plan: check the price on the official website. The kit doesn't use an API key or charge per use.

- **🧠 AI:** Breaks the topic into up to 12 claims, finds the sources, assigns the labels, and, if you want, fills in the page. Uses your plan's limit, free or paid.
- **⚙️ Software, no AI:** The Python checker verifies labels, reasons, and links, and the browser builds the cards, scorecard, and table. It runs on your computer, without using any AI.

## What’s in the kit

This kit helps you see, claim by claim, what’s verified, what’s unproven theory, and what’s narrative in what someone sent you, with a link to the source so you can check for yourself. Here’s what you get:

**The main pieces**

- **[The ready-to-use prompt](pedido.en.md)**: asks your AI for up to 12 claims about the topic, each with a label, an explanation, and a source, plus the scorecard at the end.
- **[The 4-label method](metodo.en.md)**: tells the AI when to use each label and forbids making up sources: if there's no source, the label is "Couldn’t verify."
- **[The visual page guide (in Portuguese)](PAGINA.md)**: walks Claude Code or Codex, step by step, from the topic to a finished, checked page.
- **[The page template](modelo/pagina.html)**: turns the data the AI fills in into cards with a stamp, a scorecard, a bar, and a table, and opens without internet.
- **[The page checker](confere.py)**: checks that every claim has a valid label, an explanation, and a source link. It doesn’t open the links: reading the source is up to you.

**What else is included**

- **[Two example pages](exemplos/dez-dimensoes.html)**: show the visual result for two cases: the 10 dimensions video and the 10% of the brain myth.
- **[Three example chats (in Portuguese)](exemplos/conversa-agua.md)**: show real AI answers about the 8 glasses of water, the 10% of the brain, and the Moon drifting away.
- **[The prompt and the method in English and Spanish](pedido.en.md)**: provide the same prompt and the same rules for anyone who wants the answer in another language.
- **[The checker tests](tests/test_confere.py)**: verify, in Python, that the checker accepts a correct page and catches errors like a label with no source.

---

## Technical setup

The chat option requires no installation. To build the visual page, use the setup below.

- **Prerequisites**  
  Git, Python 3.8 or later (standard library only), and an AI tool that can create files, such as Claude Code (paid Anthropic plan) or Codex (paid OpenAI plan). Use the chat option if you lack these prerequisites.
- **Files**

| File | Purpose |
|---|---|
| `metodo.md` (in Portuguese) | Rules for the four labels, which the prompt asks the AI to read |
| `pedido.en.md` | The English prompt to copy |
| `PAGINA.md` (in Portuguese) | Step-by-step instructions for the AI to build the visual page |
| `modelo/pagina.html` | The page template. The AI fills in only the `<script id="dados">` block (JSON). The cards, stamps, tally, and table are generated automatically and work offline. |
| `confere.py` | Checks the page for valid labels, explanations, and source links for all labels except ❔. It also checks that there are at most 12 claims and that every required part of the template is present. |
| `tests/test_confere.py` | 11 tests for the validator |
| `exemplos/` (in Portuguese) | Sample pages and chat responses |

- **How it works**  
  The page stores its data as JSON inside the HTML file. The template’s JavaScript reads the JSON and renders the cards one at a time, stamping each with its label. It also renders the tally, bar, and table. With `prefers-reduced-motion`, everything appears in its final state immediately. The validator reads the same JSON and checks the page structure. You open the source links and read the sources yourself.
- **Tests**

```bash
git clone https://github.com/inematds/verdade-ou-narrativa
cd verdade-ou-narrativa
python3 -m unittest discover -s tests      # 11 tests
python3 confere.py exemplos/*.html         # ✓ for both examples
```

### Test results (December 16, 2026)

The test ran Claude via `claude -p` with web search enabled.

- Three chats (8 glasses of water, 10% of the brain, and the Moon moving away) and one visual page (10% of the brain again) produced 43 cards. Every card included a label, an explanation, and a source.
- Automated requests could open 24 of the 31 source links. The other seven were on sites that block bots, such as Mayo Clinic and The BMJ, and returned HTTP 403 or timed out.
- Each chat took 50 to 59 seconds. The visual page took 111 seconds and passed `confere.py` on the first try.

During the test, the link to `metodo.md` (in Portuguese) still returned HTTP 404 because the repository had yet to be published. The AI tools followed the rules embedded in the prompt for that situation.

## The process from start to finish

| Step | What happens | Command | Who does it |
|---|---|---|---|
| 1 | Copy the prompt from the guide and replace the topic | — | 🧠 You |
| 2a | In chat, the AI responds with the cards and tally | — | 🤖 The chat AI |
| 2b | For the visual page, the AI clones the repo and fills in `modelo/pagina.html` | `git clone https://github.com/inematds/verdade-ou-narrativa` | 🤖 Claude Code / Codex |
| 3 | The script validates the page | `python3 confere.py saida/verdade-<assunto>.html` | ⚙️ Script |
| 4 | Open the page and click the source links | Open the `.html` file in a browser | 🧠 You |
| 5 | Run the tests before changing the template | `python3 -m unittest discover -s tests` | ⚙️ Script |

## Three ways to explore the project

- **Roadmap (understand)** — The [guide](https://inematds.github.io/verdade-ou-narrativa/guia/en/).
- **Kit (use)** — This repository contains the template, validator, and tests.
- **Playbook (build from scratch)** — A playbook is still pending. The kit is small enough to read directly.

## More at INEMA.CLUB

Find free guides and kits at **https://inema.club**