# Council Agent

**Um revisor multiperspectiva para [OpenCode](https://opencode.ai) que devolve achados verificáveis, não opiniões.**

![License: MIT](https://img.shields.io/badge/license-MIT-f0b429) ![For OpenCode](https://img.shields.io/badge/for-OpenCode-67e8f9)

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · Português · [日本語](README.ja.md) · [한국어](README.ko.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md)

**Site:** https://ildargiv.github.io/council-agent/

---

O Council faz um mesmo agente olhar o mesmo artefato através de várias lentes incompatíveis — advogado do diabo, usuário iniciante, usuário exausto às 3 da manhã, usuário hostil, auditor, engenheiro de segurança, advogado, plantonista, mantenedor — e transforma isso num relatório priorizado.

A maioria das revisões produz uma única voz, e uma única voz tem pontos cegos. O Council força o artefato por perspectivas que discordam de propósito, e depois torna cada afirmação verificável: **local, cenário, esperado vs real, como verificar**. Ele nunca diz apenas "isso pode ser um problema".

## Por que Council

- **Steelman primeiro.** A versão mais forte da sua intenção é declarada antes de qualquer ataque, para que a crítica atinja o real, não um espantalho.
- **Evidência ou não é achado.** Cada achado traz local, cenário, esperado vs real e uma forma de verificar.
- **Discordância é recurso.** Quando dois papéis querem coisas opostas, o Council não tira a média. Ele transforma o conflito numa decisão com um preço de cada lado.
- **Ele não vence.** O objetivo é clareza para quem vai decidir, não a maior lista de reclamações.

## Como uma revisão funciona

1. **Passaporte** — o que é, para quem, o que promete. Três a cinco linhas.
2. **Steelman** — a versão mais forte da intenção, antes de qualquer ataque.
3. **Seleção de papéis** — quais lentes cabem neste artefato e por quê. Uma linha por papel.
4. **Execução** — cada papel relata: o que verificou, o que encontrou, o que não conseguiu.
5. **Contrainterrogatório** — onde os papéis se contradizem, o conflito vira uma decisão com preço por opção.
6. **Ordenação** — `Blockers` → `Should fix` → `Polish` → `Open questions`.
7. **Veredito** — uma linha e o próximo passo.

## Os papéis

- **Antagonistas** — advogado do diabo, steelman, red team, cético do "prove".
- **Usuários** — novato do primeiro dia, exausto às 3h, usuário hostil, usuário com limitações de acessibilidade, estrangeiro cultural.
- **Lentes profissionais** — auditor, engenheiro de segurança, advogado, plantonista, engenheiro de carga, engenheiro do caos, mantenedor dois anos depois, arquivista.
- **Papéis de produto** — quem paga, concorrente, jornalista de escândalo, paranoico de privacidade.

O Council escolhe 3–7 papéis que cabem no artefato. Uma ferramenta CLI não precisa das mesmas lentes que um fluxo de pagamento ou um README público.

## Modos

| Modo | O que faz |
|---|---|
| `quick` | 3 papéis, relatório curto |
| `council` | padrão: 5–7 papéis |
| `as <role>` | uma lente, a fundo |
| `red team` | só ataque |
| `steelman` | só defesa |

## Modo multicérebro

`council-lead` pode distribuir várias instâncias do Council entre modelos diferentes e sintetizar o que volta. Cada cérebro recebe um foco, para os relatórios não virarem quatro cópias da mesma revisão:

| Cérebro | Foco |
|---|---|
| A | Red team — advogado do diabo + ataque |
| B | Usuário — iniciante, exausto, hostil, acessibilidade |
| C | Operações — auditor, plantonista, mantenedor, caos |
| D | Defesa — steelman, advogado, concorrente, privacidade |

O valor está na síntese:

- **Consenso** (2+ cérebros independentes) → alta confiança.
- **Achado de um só cérebro** → verifique antes de confiar.
- **Contradição** → não é averageda. Vira uma decisão com o preço de cada opção.

## Política de modelos

`council-lead` classifica modelos por preço do catálogo do OpenCode em tempo de execução, nunca de memória:

- **Modelos locais** — grátis, mas mais lentos e piores em contexto longo. Ótimos para recortes curtos e rascunhos.
- **Modelos gratuitos na nuvem** — para amplitude em paralelo sem fatura.
- **Modelos pagos** — só com consentimento explícito. Nunca gastos por padrão.

## Relatório de exemplo

Revisado: [`examples/buggy_invoice.py`](examples/buggy_invoice.py) no modo `quick`.

![Council revisando um pequeno script Python](docs/assets/terminal-demo.svg)

> **Veredito: needs work** — o caminho feliz imprime, mas entrada vazia, descontos desonestos e moedas misturadas produzem dinheiro errado.
>
> **Bloqueadores:** `average_invoice([])` divide por zero; `apply_discount(data, 150)` gera faturas negativas; USD e EUR são somados como se fossem a mesma moeda.

## O que há no repositório

```text
agents/
  council.md        # o cérebro revisor (somente leitura)
  council-lead.md   # o líder: mapeia, escolhe, dispara, sintetiza
docs/
  index.html        # a landing page (GitHub Pages)
  assets/           # demo de terminal
examples/
  buggy_invoice.py  # o artefato de demo
```

## Instalação

Copie os agentes para um destes diretórios:

```text
.opencode/agents/          # só o projeto atual
~/.config/opencode/agents/ # global, todos os projetos
```

O OpenCode recarrega agentes a quente — sem reiniciar. Sem dependências, sem build: apenas agentes Markdown.

## Uso

- Selecione `council-lead` como agente principal da sessão e peça para revisar um projeto.
- Ou rode `council` como subagente num artefato específico.
- Exemplos: `Revise este PR como council`, `Faça red team deste design de API`, `Revise este documento como advogado`.

## FAQ

**O Council edita meu código?**
Não. O revisor roda em modo somente leitura (`edit` é negado por permissões). Ele relata; você decide.

**O que posso revisar?**
Código, diffs, documentos, prompts, specs de UI, esquemas, conjuntos de dados, READMEs.

**Quantos papéis rodam?**
3–7 por execução, conforme o modo e o artefato.

**Meu código é enviado para algum lugar?**
Ele roda na sua sessão do OpenCode com o modelo que você configurou. Não há serviço externo.

**Como ativo o modo multicérebro?**
Selecione `council-lead`. Ele propõe uma lista de modelos e focos, e pergunta antes de gastar.

**Posso adicionar meus próprios papéis?**
Sim. Edite o catálogo de papéis em `agents/council.md`.

## Limitações

- É um revisor, não uma suíte de testes completa. Pode rodar verificações seguras, mas não substitui CI.
- Achados que não pôde verificar são marcados **Not checked** em vez de inventados.
- A qualidade das personas depende do modelo. Modelos fracos podem virar teatro de personagens.
- Não toma decisões de produto por você. Torna os trade-offs visíveis.

## Licença

MIT. Veja [LICENSE](LICENSE).
