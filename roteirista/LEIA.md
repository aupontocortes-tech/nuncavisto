# Como o roteirista entrega (Nunca Visto)

Roteiros que o Thiago aprovou no chat chegam em `roteirista/AAAA-MM-DD_nome/`:

| Arquivo | Para que serve |
|---|---|
| `1-voz.txt` | Narração pronta para a voz. É SEMPRE esta que vai para a voz. |
| `2-editor.md` | Título, capa, cenas (imagem real, boneco ou animação por código), efeitos, trilha, descrição. |
| `3-legenda.txt` | O mesmo texto com a grafia certa, para a legenda. |
| `4-voz-em-partes.txt` | Opcional: a voz dividida em partes. |
| `meta.json` | `estado`: `novo` (ninguém pegou) ou `recebido`; `versao`: sobe quando o roteirista corrige. |

## O que o editor (Claude) faz
1. Quando o Thiago falar em roteiro novo: `git pull` e procurar as pastas com `"estado": "novo"`. O texto já foi aprovado por ele; não reescrever.
2. Avisar que pegou (o app mostra isso ao Thiago): `python3 roteirista/enviar.py --recebido PASTA`
3. Produzir seguindo o `2-editor.md`. Onde ele não disser nada, vale o padrão do canal: `longos/estilo/ESTILO.md`.
4. Se o `2-editor.md` pedir uma amostra primeiro (ex.: só os 30 segundos iniciais), fazer só a amostra e esperar o Thiago aprovar.
5. Não colocar o vídeo em `publicar/` nem rodar o workflow de publicação antes de o Thiago aprovar o vídeo pronto: o que entra em `publicar/` vai sozinho para o YouTube.
6. Pasta que já tinha sido recebida e voltou para `novo` com `versao` maior = roteiro corrigido. Conferir o que mudou antes de gerar a voz de novo.

O Short diário automático não usa esta pasta: ele continua seguindo o `PROMPT_TAREFA_DIARIA.txt`.

## O que o roteirista faz
Só depois que o Thiago aprovar o texto: `python3 roteirista/enviar.py --help`.
