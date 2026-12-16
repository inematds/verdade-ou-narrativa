# The verdade-ou-narrativa method

Rules the AI follows to distinguish proven facts, unproven theories, and narratives on a given topic. The guide’s prompt tells the AI to read this file. Anyone who can’t open links gets a summary of these rules in the prompt itself.

## 1. Identify the claims

- Review the material: pasted text, a link, a video description, or just a topic.
- List the main claims, **up to 12**. Write each one as **a single sentence in your own words**. Do not copy the original text.
- A claim is something that can be checked (“the GPS clock runs fast,” “each choice creates a universe”). Leave out pure opinions (“the video is beautiful”).

## 2. Label each claim

| Label | When to use it | What to show |
|---|---|---|
| ✅ **Verified** | It has been measured, tested, or documented by a reliable source. | A link to a source, such as a study, an official agency, a measurement, or a reputable encyclopedia. |
| 🟡 **Unproven theory** | It is a serious hypothesis that experts have studied and that remains unconfirmed. | A link to a source showing that it is a hypothesis. |
| ❌ **Narrative** | It is presented as fact, but it is a story, an opinion, an exaggeration, or contradicted by the source. | A link to a source showing what is true, or the phrase “no reliable source says this.” |
| ❔ **Couldn’t verify** | You could not find a source, or the topic is too recent. | Say what you looked for and what you could not find. |

Rules that always apply:

- **Never make up a source.** If you haven’t opened a source or don’t genuinely know it, use ❔.
- **“Unproven” does not mean “false.”** 🟡 means the claim has yet to be confirmed.
- **“Narrative” is a label.** Explain calmly what the source shows.
- If your tool can search the web, use it. Otherwise, say at the start of your answer, “I checked this against what I already know, without searching the web.”

## 3. Show the result

Use one card per claim, always in this order:

```
✅ Verified — <the claim in your own words>
Why: <one sentence>
Source: <source name> — <link>
```

At the end:

```
Score: ✅ 3 · 🟡 1 · ❌ 4 · ❔ 1
In one sentence: <what is true about the topic and what is narrative>
```

## 4. The visual page (Claude Code, Codex, or another AI that creates files)

Follow [PAGINA.md](PAGINA.md) (in Portuguese): turn the cards into an HTML page with animated labels, a scoreboard, and a table. Then the checker (`confere.py`) reports any missing sources or labels.

## Worked example

[The video about the 10 dimensions](exemplos/dez-dimensoes.html) (in Portuguese) covers 11 claims with sources. Five are proven and six are narratives. The longer version, with an animation for each dimension, is available at [inematds.github.io/dez-dimensoes/guia/](https://inematds.github.io/dez-dimensoes/guia/).