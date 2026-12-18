<p align="center"><img src="assets/demo.gif" alt="ARA 1434 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1434 logo" width="120"></p>

# ARA 1434 — Radio Telescope Notebook

**Planeje observações de rádio banda a banda — comprimento de onda, resolução e linhas protegidas, offline.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1434/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1434 planeja observações de radiotelescópio: para cada alvo encontra a banda do receptor (P a W), comprimento de onda, resolução angular da antena, área coletora e avisa sobre linhas espectrais protegidas como a linha do hidrogênio em 1420 MHz. Soma tempo de integração e bandas usadas.

- dish array field — dark premium glass dashboard, accent `#a78bfa`
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo
- Python standard library only, zero dependencies

## Interface

![ARA 1434](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1434 demo
./bin/ara1434 plan exemplo/observacoes.json
./bin/ara1434 grafico assets/grafico.svg
./bin/ara1434 serve   # http://127.0.0.1:14340
make check
```

## Demo determinística

```text
ARA 1434 — Radio Telescope Notebook (demo, 2026-12-18)
- HI galaxy survey       L       1420.4 MHz  lambda   21.11 cm  res  2124.49 arcsec  120 min
- OH maser               L       1665.4 MHz  lambda   18.00 cm  res  1811.95 arcsec  60 min
- Pulsar timing          L       1400.0 MHz  lambda   21.41 cm  res   841.97 arcsec  45 min
- Continuum source       C       5000.0 MHz  lambda    6.00 cm  res   603.53 arcsec  30 min
- Water maser            K      22235.0 MHz  lambda    1.35 cm  res   135.72 arcsec  90 min
5 targets · 345 min · bands C, K, L · protected 4
```

## Entrada de exemplo

See [`exemplo/`](exemplo/) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1434","porta":14340}` |
| GET | `/api/demo` | demo determinística |
| POST | `/api/plan` | cálculo principal |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Apenas estimativas de planejamento (limite de difração de uma antena). Não substitui agendamento do observatório, levantamentos de interferência ou manuais do receptor.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
