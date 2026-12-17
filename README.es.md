<p align="center"><img src="assets/demo.gif" alt="ARA 1366 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1366 logo" width="120"></p>

# ARA 1366 — Guía de Fiestas Populares

**Un calendario azul cielo junino que convierte historias de fiestas en una ruta que cabe en tus días.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1366/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1366 te guía por las fiestas populares: indica el mes, cuántos días tienes y qué te encanta (música, comida, danza, fe…), y puntúa cada fiesta por atractivo, coincidencia de intereses y época, encaja la mejor ruta en tus días, ordena las paradas cronológicamente y cuenta una historia breve de cada parada — sin conexión, con pueblos ficticios en la demo.

- Calendario de fiestas azul cielo junino con paradas marcadas por día
- Nota = atractivo ×6 + coincidencia de intereses (hasta 24) + época (hasta 16)
- Ruta que cabe en tus días, en orden cronológico, con costo total
- Una historia breve por parada en EN/PT/ES
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1366](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1366 demo
./bin/ara1366 guide exemplo/festas.json
./bin/ara1366 grafico assets/grafico.svg
./bin/ara1366 serve   # http://127.0.0.1:13660
make check
```

## Demo determinista

```text
ARA 1366 — Popular Festivals Guide (demo, 2026-12-17)
- 06/07 Festa do Divino da Serra   Serra Clara          score  76.0  2d  R$ 260
- 06/23 São João do Vale           Vale do Milho        score  94.0  3d  R$ 420
- 06/27 Boi da Lagoa               Lagoa Serena         score  82.0  2d  R$ 380
route: 3 stops · 7/7 days · total est. R$ 1060 · 7 festivals scored
```

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. `{"month":6,"days":7,"interests":["music","food"],"festivals":[{...}]}`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1366","porta":13660}` |
| GET | `/api/demo` | demo determinista |
| POST | `/api/guide` | guiar `{"month":...,"days":...,"interests":[...],"festivals":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Pueblos, fechas, costos e historias de la demo son ficticios; la guía planifica solo sobre fiestas que listas y no verifica calendarios reales, entradas, transporte ni seguridad. Confirma fechas y condiciones en los canales oficiales de cada fiesta antes de viajar.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
