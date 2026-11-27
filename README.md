# Capas_API

Dados públicos que o app **Capas** (TrimUI Brick / NextUI) baixa: resumos em português, boletins dos jogos, troféus e detonados traduzidos.

O Brick lê tudo direto daqui (`raw.githubusercontent.com`), sem chave. Ele baixa o `indice.tsv`, compara o md5 de cada arquivo com o que já tem e baixa só o que mudou. Sem internet, continua com o que guardou.

## Pastas

| Pasta | O que tem | Formato |
|---|---|---|
| `resumos/<TAG>.tsv.gz` | Sinopse em português (PT-BR) | `nome do jogo na base` TAB `texto` |
| `boletins/<TAG>.txt` | Página completa do jogo | blocos `## TAG\|nome` com `historia=`, `personagens=`, `importancia=`, `jogabilidade=`, `curiosidades=` |
| `trofeus_pt/<id>.tsv` | Troféus traduzidos (id do jogo no RetroAchievements) | `id do troféu` TAB `título` TAB `descrição` |
| `detonados_pt/<id>.txt` | Detonado traduzido | texto livre |
| `fonte/` | Material de origem (resumos em inglês) | não é baixado pelo Brick |
| `ferramentas/` | Scripts do agente | não é baixado pelo Brick |
| `indice.tsv` / `indice.json` | Lista de arquivos com md5 e tamanho | gerado por `ferramentas/gerar_indice.py` |

`TAG` é a sigla do console no NextUI: GB, GBC, GBA, FC, SFC, MD, SMS, GG, PS, PCE, A2600, A7800, LYNX, NGPC...

## Regras

- **Só informação pública sobre os jogos.** Nunca entra chave de API, conta, progresso pessoal, save ou lista das ROMs de alguém.
- Nunca entra ROM, BIOS ou arquivo de jogo.
- Texto em português do Brasil.
- Sempre rodar `python3 ferramentas/gerar_indice.py` antes do commit.

Quem trabalha aqui no dia a dia é o agente descrito em `CLAUDE.md`; a lista do que falta está em `tarefas.md`.
