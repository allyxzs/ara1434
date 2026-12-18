<p align="center"><img src="assets/demo.gif" alt="ARA 1434 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1434 logo" width="120"></p>

# ARA 1434 — Radio Telescope Notebook

**Planifica observaciones de radio banda a banda — longitud de onda, resolución y líneas protegidas, sin conexión.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1434/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1434 planifica observaciones de radiotelescopio: para cada objetivo encuentra la banda del receptor (P a W), longitud de onda, resolución angular de la antena, área colectora y avisa sobre líneas espectrales protegidas como la línea del hidrógeno en 1420 MHz. Suma tiempo de integración y bandas usadas.

- dish array field — dark premium glass dashboard, accent `#a78bfa`
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo
- Python standard library only, zero dependencies

## Interfaz

![ARA 1434](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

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

## Entrada de ejemplo

See [`exemplo/`](exemplo/) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1434","porta":14340}` |
| GET | `/api/demo` | demo determinística |
| POST | `/api/plan` | cálculo principal |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Solo estimaciones de planificación (límite de difracción de una antena). No sustituye la programación del observatorio, estudios de interferencia ni manuales del receptor.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
