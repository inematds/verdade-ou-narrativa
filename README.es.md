# 🔎 Verdade ou Narrativa — Verdad o Narrativa

[![Verdade ou Narrativa](guia/assets/banner-es.jpg)](https://inematds.github.io/verdade-ou-narrativa/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Recibiste un video, una publicación o una noticia y quieres saber qué hay de cierto. Verdade ou Narrativa es un kit gratuito con una solicitud lista para pegar en tu IA. Solo tienes que cambiar el tema. La IA desglosa el tema en afirmaciones y le asigna a cada una un sello con su fuente: ✅ comprobado, 🟡 teoría sin pruebas, ❌ narrativa o ❔ no se pudo verificar. Puedes elegir entre recibir la respuesta en el chat (ChatGPT, Claude, Gemini) o pedirle a Claude Code o Codex que cree una página visual.

## 📖 Guía de uso

Guía completa con página de presentación e instrucciones paso a paso: **https://inematds.github.io/verdade-ou-narrativa/guia/es/**

## La solicitud

Copia el texto, cambia la línea del tema y pégalo en tu IA. El mismo texto está en [pedido.es.md](pedido.es.md).

```
Quiero verificar un tema con el método «verdad o narrativa».
Tema: [ESCRIBE AQUÍ: el tema, el enlace o el texto que recibiste]

Reglas (el método completo está en https://github.com/inematds/verdade-ou-narrativa/blob/main/metodo.es.md; si no puedes abrirlo, sigue estas reglas):
1. Enumera las afirmaciones principales del tema, hasta un máximo de 12, cada una con tus propias palabras y sin copiar el original.
2. Asigna un sello a cada afirmación: ✅ Comprobado (medido o documentado), 🟡 Teoría sin pruebas (hipótesis seria, aún sin confirmar), ❌ Narrativa (se presenta como un hecho, pero es un relato, una opinión, una exageración o la fuente dice lo contrario) o ❔ No se pudo verificar.
3. Cada sello requiere una fuente con enlace. Nunca inventes una fuente: si no hay fuente, el sello es ❔. «Sin pruebas» no significa «falso».
4. Muestra una tarjeta por afirmación: el sello, la afirmación, «Por qué:» con una explicación en una frase y «Fuente:» con el enlace.
5. Al final, muestra el recuento de cada sello y resume en una frase qué es verdad y qué es narrativa.
6. Si puedes buscar en internet, hazlo. Si no puedes, avisa al principio de la respuesta.
6b. Responde en español.
Si puedes crear archivos en mi computadora (Claude Code, Codex): descarga https://github.com/inematds/verdade-ou-narrativa, sigue las instrucciones de PAGINA.md y entrégame también la página visual.
```

## Ejemplos

- La página visual de [El video de las 10 dimensiones](https://inematds.github.io/verdade-ou-narrativa/exemplos/dez-dimensoes.html) (en portugués) analiza 11 afirmaciones, 5 con ✅ y 6 con ❌. La versión larga, con una animación por dimensión, está en la guía [dez-dimensoes](https://inematds.github.io/dez-dimensoes/guia/) (en portugués).
- Claude Code creó la página visual de [El 10 % del cerebro](https://inematds.github.io/verdade-ou-narrativa/exemplos/cerebro-10-por-cento.html) (en portugués) siguiendo la solicitud en la prueba del 16/12/2026.
- En los chats de la misma prueba se analizaron [8 vasos de agua](exemplos/conversa-agua.md) (en portugués), [el 10 % del cerebro](exemplos/conversa-cerebro.md) (en portugués) y [el alejamiento de la Luna](exemplos/conversa-lua.md) (en portugués).

## Cuánto cuesta

La guía y el kit son gratuitos. En el chat, la versión gratuita de ChatGPT, Claude o Gemini basta. Solo la página visual requiere Claude Code o Codex, que usan un plan de pago: consulta el precio en el sitio oficial. El kit no usa clave de API ni cobra por uso.

- **🧠 IA:** Divide el tema en hasta 12 afirmaciones, busca las fuentes, asigna los sellos y, si quieres, completa la página. Consume el límite de tu plan, gratuito o de pago.
- **⚙️ Programa, sin IA:** El verificador en Python revisa sellos, porqués y enlaces, y el navegador arma tarjetas, marcador y tabla. Corre en tu computadora, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a ver, afirmación por afirmación, qué está comprobado, qué es teoría sin pruebas y qué es narrativa en lo que recibiste, con el enlace a la fuente para verificarlo. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[La instrucción lista para usar](pedido.es.md)**: le pide a tu IA hasta 12 afirmaciones sobre el tema, cada una con su sello, su explicación y su fuente, y el marcador al final.
- **[El método de los 4 sellos](metodo.es.md)**: le explica a la IA cuándo usar cada sello y le prohíbe inventar fuentes: si no hay fuente, el sello dice "no se pudo verificar".
- **[La guía de la página visual (en portugués)](PAGINA.md)**: guía a Claude Code o a Codex, paso a paso, desde el tema hasta la página lista y verificada.
- **[La plantilla de la página](modelo/pagina.html)**: convierte los datos que completa la IA en tarjetas con sello, marcador, barra y tabla, y se abre sin internet.
- **[El verificador de la página](confere.py)**: revisa que cada afirmación tenga un sello válido, una explicación y un enlace a la fuente. No abre los enlaces: leer la fuente te toca a ti.

**Qué más incluye**

- **[Dos páginas de ejemplo](exemplos/dez-dimensoes.html)**: muestran el resultado visual en dos casos: el video de las 10 dimensiones y el mito del 10% del cerebro.
- **[Tres chats de ejemplo (en portugués)](exemplos/conversa-agua.md)**: muestran respuestas reales de la IA sobre los 8 vasos de agua, el 10% del cerebro y la Luna que se aleja.
- **[La instrucción y el método en inglés y español](pedido.en.md)**: traen la misma instrucción y las mismas reglas para quien quiere la respuesta en otro idioma.
- **[Las pruebas del verificador](tests/test_confere.py)**: comprueban, en Python, que el verificador acepte una página correcta y rechace errores como un sello sin fuente.

---

## Instalación técnica

Puedes usar el chat sin instalar nada. Para crear la página visual, necesitas lo siguiente.

- **Requisitos previos.** Git, Python 3.8 o posterior (solo la biblioteca estándar) y una IA capaz de crear archivos, como Claude Code (plan de pago de Anthropic) o Codex (plan de pago de OpenAI). Si no dispones de ellos, usa el chat.
- **Archivos**

| Archivo | Para qué sirve |
|---|---|
| `metodo.md` (en portugués) | Contiene las reglas de los 4 sellos que la solicitud le pide a la IA que lea |
| `pedido.es.md` | Contiene la solicitud lista para copiar |
| `PAGINA.md` (en portugués) | Guía a la IA paso a paso para crear la página visual |
| `modelo/pagina.html` | Plantilla de la página. La IA solo rellena el bloque `<script id="dados">` (JSON). Las tarjetas, los sellos, el recuento y la tabla se generan automáticamente sin conexión |
| `confere.py` | Comprueba que la página tenga como máximo 12 afirmaciones y conserve todos los elementos de la plantilla. También verifica que cada afirmación tenga un sello válido, una explicación y una fuente con enlace, salvo las marcadas con ❔, que pueden ir sin fuente |
| `tests/test_confere.py` | Contiene 11 pruebas del verificador |
| `exemplos/` (en portugués) | Contiene páginas y respuestas de ejemplo |

- **Cómo funciona por dentro.** La página guarda los datos en formato JSON dentro del propio HTML. El JavaScript de la plantilla lee esos datos y genera las tarjetas, que aparecen una a una con su sello, junto con el recuento, la barra y la tabla. Con `prefers-reduced-motion`, todo aparece directamente en su estado final. El verificador lee el mismo JSON y comprueba la estructura sin abrir los enlaces. Tú puedes abrirlos para leer las fuentes.
- **Pruebas**

```bash
git clone https://github.com/inematds/verdade-ou-narrativa
cd verdade-ou-narrativa
python3 -m unittest discover -s tests      # 11 testes
python3 confere.py exemplos/*.html         # ✓ nos dois exemplos
```

### Resultados de la prueba (16/12/2026)

Se probó Claude con `claude -p` y la búsqueda en internet activada.

- Los 3 chats (8 vasos de agua, el 10 % del cerebro y el alejamiento de la Luna) y la página visual (también sobre el 10 % del cerebro) generaron 43 tarjetas en total, todas con sello, explicación y fuente.
- La comprobación automática pudo abrir 24 de los 31 enlaces a las fuentes. Los otros 7 correspondían a sitios que bloquean el acceso automatizado, como Mayo Clinic y The BMJ, y devolvieron un error 403 o agotaron el tiempo de espera.
- Cada chat tardó entre 50 y 59 segundos. La página tardó 111 segundos y pasó la comprobación de `confere.py` al primer intento.

Durante la prueba, el enlace a `metodo.md` (en portugués) todavía devolvía un error 404 porque el repositorio aún no se había publicado. Las IA siguieron las reglas incluidas en la propia solicitud para ese caso.

## El proceso, de principio a fin

| Paso | Qué ocurre | Comando | Quién lo hace |
|---|---|---|---|
| 1 | Copias la solicitud de la guía y cambias el tema | — | 🧠 tú |
| 2a | En el chat, la IA responde con las tarjetas y el recuento | — | 🤖 la IA del chat |
| 2b | Para crear la página, la IA descarga el repositorio y rellena `modelo/pagina.html` | `git clone https://github.com/inematds/verdade-ou-narrativa` | 🤖 Claude Code / Codex |
| 3 | Se verifica la página | `python3 confere.py saida/verdade-<assunto>.html` | ⚙️ script |
| 4 | Abres la página y haces clic en los enlaces a las fuentes | abrir el `.html` en el navegador | 🧠 tú |
| 5 | Para el mantenimiento, se ejecutan las pruebas antes de cambiar la plantilla | `python3 -m unittest discover -s tests` | ⚙️ script |

## Tres perspectivas

- Para entender el método, consulta la guía. **Roadmap** · [Guía de uso](https://inematds.github.io/verdade-ou-narrativa/guia/es/).
- **Kit (usar).** Este repositorio contiene la plantilla, el verificador y las pruebas.
- **Playbook (construir desde cero).** Todavía no hay uno. El kit es lo bastante pequeño como para leerlo directamente.

## Más en INEMA.CLUB

Guías y kits gratuitos en **https://inema.club**