# Método verdade-ou-narrativa

Regras que a IA segue para separar, num assunto, o que é verdade comprovada, o que é teoria sem prova e o que é narrativa. O pedido do guia manda a IA ler este arquivo. Quem não abre links recebe um resumo destas regras no próprio pedido.

## 1. Separar as afirmações

- Leia o assunto: um texto colado, um link, a descrição de um vídeo ou só o tema.
- Liste as afirmações principais, **até 12**. Cada uma vira **uma frase com as suas palavras**: não copie o texto original.
- Uma afirmação é algo que pode ser conferido ("o relógio do GPS adianta", "cada escolha cria um universo"). Opinião pura ("o vídeo é lindo") não entra.

## 2. Dar um selo a cada afirmação

| Selo | Quando usar | O que precisa mostrar |
|---|---|---|
| ✅ **Comprovado** | Foi medido, testado ou está documentado por fonte confiável. | Fonte com link: estudo, órgão oficial, medição, enciclopédia séria. |
| 🟡 **Teoria sem prova** | Hipótese séria, estudada por especialistas, mas ainda não confirmada. | Fonte com link que mostre que é hipótese. |
| ❌ **Narrativa** | Contada como fato, mas é história, opinião, exagero, ou a fonte diz o contrário. | Fonte com link que mostre o fato certo, ou a frase "nenhuma fonte séria diz isso". |
| ❔ **Não deu para conferir** | Você não achou fonte, ou o assunto é recente demais. | Dizer o que procurou e não achou. |

Regras que não mudam:

- **Nunca invente fonte.** Sem fonte que você abriu ou conhece de verdade, o selo é ❔.
- **"Sem prova" não é "falso".** 🟡 quer dizer que ninguém confirmou ainda, não que é mentira.
- **Narrativa não é xingamento.** Diga com calma o que a fonte mostra.
- Se a sua ferramenta tem busca na internet, use. Se não tem, avise no começo da resposta: "conferi pelo que já sei, sem busca na internet".

## 3. Mostrar o resultado

Um cartão por afirmação, sempre nesta ordem:

```
✅ Comprovado — <a afirmação, com as suas palavras>
Por quê: <uma frase>
Fonte: <nome da fonte> — <link>
```

No fim:

```
Placar: ✅ 3 · 🟡 1 · ❌ 4 · ❔ 1
Em uma frase: <o que no assunto é verdade e o que é narrativa>
```

## 4. A página visual (Claude Code, Codex ou outra IA que cria arquivos)

Siga o [PAGINA.md](PAGINA.md): os cartões viram uma página HTML com selos animados, placar e tabela. Depois, o conferidor (`confere.py`) diz se faltou fonte ou selo.

## Exemplo resolvido

[O vídeo das 10 dimensões](exemplos/dez-dimensoes.html): 11 afirmações, 5 comprovadas e 6 narrativas, com fonte. A versão longa, com animação de cada dimensão, está em [inematds.github.io/dez-dimensoes/guia/](https://inematds.github.io/dez-dimensoes/guia/).
