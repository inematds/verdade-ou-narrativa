# A página visual (para IA que cria arquivos)

Este arquivo é para a IA que trabalha com arquivos no seu computador, como o Claude Code ou o Codex. Ela segue estes passos quando você cola o pedido do guia.

1. Leia o [metodo.md](metodo.md) e siga as regras: até 12 afirmações, com as suas palavras; um selo para cada uma; fonte com link; sem fonte, o selo é `nao-conferido`.
2. Copie `modelo/pagina.html` para `saida/verdade-<assunto-curto>.html`. Use letras minúsculas, sem acento e com hífen, por exemplo `saida/verdade-cafe-e-coracao.html`.
3. Na cópia, mexa **só** no `<title>` e no bloco `<script type="application/json" id="dados">`:
   - `idioma`: `pt`, `en` ou `es`, a língua da conversa (muda os rótulos da página);
   - `assunto`: uma frase;
   - `origem`: de onde veio (vídeo, post, notícia), sem copiar o conteúdo;
   - `conferido_em`: a data de hoje, no formato AAAA-MM-DD;
   - `busca_na_internet`: `true` se você buscou na internet, `false` se respondeu pelo que já sabia;
   - `afirmacoes`: uma por item, com `texto`, `selo` (`comprovado`, `teoria`, `narrativa` ou `nao-conferido`), `porque` (uma frase) e `fonte` (`{"nome": …, "url": …}`, ou `null` quando o selo é `nao-conferido`);
   - `em_uma_frase`: o que no assunto é verdade e o que é narrativa.
4. Rode `python3 confere.py saida/verdade-<assunto>.html`. Se ele apontar um problema, corrija e rode de novo, até aparecer ✓.
5. Abra a página no navegador. Os cartões aparecem um por um e recebem o carimbo do selo. O placar, a barra e a tabela se montam sozinhos a partir dos dados.
6. Responda à pessoa com o caminho do arquivo, o placar e a frase final. Lembre que cada fonte tem link e que vale a pena clicar.

Não altere o CSS nem o JavaScript do modelo: a página precisa funcionar sem internet e igual para todo mundo.
