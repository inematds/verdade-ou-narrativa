# Método verdad o narrativa

Reglas que sigue la IA para distinguir, dentro de un tema, qué es una verdad comprobada, qué es una teoría sin pruebas y qué es una narrativa. La instrucción de la guía le pide a la IA que lea este archivo. Quien no abra los enlaces recibe un resumen de estas reglas en la propia instrucción.

## 1. Separar las afirmaciones

- Lee el material: un texto pegado, un enlace, la descripción de un video o simplemente el tema.
- Enumera las afirmaciones principales, **hasta 12**. Redacta cada una en **una frase con tus propias palabras**. Evita copiar el texto original.
- Una afirmación es algo que se puede verificar («el reloj del GPS se adelanta», «cada elección crea un universo»). Las opiniones puras («el video es precioso») quedan fuera.

## 2. Asignar un sello a cada afirmación

| Sello | Cuándo usarlo | Qué debes mostrar |
|---|---|---|
| ✅ **Comprobado** | Se ha medido, se ha puesto a prueba o está documentado por una fuente fiable. | Un enlace a una fuente, como un estudio, un organismo oficial, una medición o una enciclopedia fiable. |
| 🟡 **Teoría sin pruebas** | Es una hipótesis seria que estudian especialistas y que sigue pendiente de confirmación. | Un enlace a una fuente que indique que es una hipótesis. |
| ❌ **Narrativa** | Se presenta como un hecho, pero es un relato, una opinión, una exageración o la fuente dice lo contrario. | Un enlace a una fuente que aclare cuál es el hecho, o la frase «ninguna fuente fiable afirma eso». |
| ❔ **No se pudo verificar** | No encontraste una fuente o el tema es demasiado reciente. | Indica qué buscaste sin encontrarlo. |

Reglas que se aplican siempre:

- **Nunca inventes una fuente.** Si no has consultado la fuente ni la conoces bien, usa el sello ❔.
- **«Sin pruebas» no significa «falso».** 🟡 indica que la teoría sigue pendiente de confirmación.
- **«Narrativa» no es un insulto.** Explica con calma qué muestra la fuente.
- Si tu herramienta permite buscar en internet, úsala. Si carece de esa función, avisa al comienzo de la respuesta con esta frase: «Verifiqué las afirmaciones con lo que ya sé, sin buscar en internet».

## 3. Mostrar el resultado

Usa una tarjeta por afirmación y sigue siempre este orden:

```
✅ Comprobado — <la afirmación, con tus propias palabras>
Por qué: <una frase>
Fuente: <nombre de la fuente> — <enlace>
```

Al final:

```
Recuento: ✅ 3 · 🟡 1 · ❌ 4 · ❔ 1
En una frase: <qué hay de verdad y qué hay de narrativa en el tema>
```

## 4. La página visual (Claude Code, Codex u otra IA que crea archivos)

Sigue las instrucciones de [PAGINA.md](PAGINA.md) (en portugués) para convertir las tarjetas en una página HTML con sellos animados, un recuento y una tabla. Después, el verificador (`confere.py`) te indica si falta alguna fuente o algún sello.

## Ejemplo resuelto

[El video de las 10 dimensiones](exemplos/dez-dimensoes.html) (en portugués) presenta 11 afirmaciones, 5 comprobadas y 6 narrativas, con sus fuentes. La versión larga, con una animación para cada dimensión, está en [inematds.github.io/dez-dimensoes/guia/](https://inematds.github.io/dez-dimensoes/guia/).