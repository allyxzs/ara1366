<p align="center"><img src="assets/demo.gif" alt="ARA 1366 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1366 logo" width="120"></p>

# ARA 1366 — Guia de Festas Populares

**Um calendário azul-céu junino que transforma histórias de festas num roteiro que cabe nos seus dias.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1366/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1366 guia você pelas festas populares: diga o mês, quantos dias você tem e o que você ama (música, comida, dança, fé…), e ele pontua cada festa por apelo, encontro de interesses e época, encaixa o melhor roteiro nos seus dias, ordena as paradas cronologicamente e conta uma história curta de cada parada — offline, com cidades fictícias na demo.

- Calendário de festas azul-céu junino com paradas marcadas por dia
- Nota = apelo ×6 + encontro de interesses (até 24) + época (até 16)
- Roteiro que cabe nos seus dias, em ordem cronológica, com custo total
- Uma história curta por parada em EN/PT/ES
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1366](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1366 demo
./bin/ara1366 guide exemplo/festas.json
./bin/ara1366 grafico assets/grafico.svg
./bin/ara1366 serve   # http://127.0.0.1:13660
make check
```

## Demo determinística

```text
ARA 1366 — Popular Festivals Guide (demo, 2026-12-17)
- 06/07 Festa do Divino da Serra   Serra Clara          score  76.0  2d  R$ 260
- 06/23 São João do Vale           Vale do Milho        score  94.0  3d  R$ 420
- 06/27 Boi da Lagoa               Lagoa Serena         score  82.0  2d  R$ 380
route: 3 stops · 7/7 days · total est. R$ 1060 · 7 festivals scored
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. `{"month":6,"days":7,"interests":["music","food"],"festivals":[{...}]}`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1366","porta":13660}` |
| GET | `/api/demo` | demo determinística |
| POST | `/api/guide` | guiar `{"month":...,"days":...,"interests":[...],"festivals":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Cidades, datas, custos e histórias da demo são fictícios; o guia planeja só sobre festas que você lista e não confere calendários reais, ingressos, transporte nem segurança. Confirme datas e condições nos canais oficiais de cada festa antes de viajar.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
