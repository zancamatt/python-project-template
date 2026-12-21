# Model card: <Model name>

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Owner | <Name> |
| Last updated | <YYYY-MM-DD> |
| Status | <Prototype / Validated / Deprecated> |

## 1. Purpose
- **What it does:** <one or two sentences>
- **Intended use:** <decision or analysis it supports, and who uses it>
- **Out of scope:** <uses it must NOT be relied on for>

## 2. Data
- **Sources:** <provider, dataset, access method>
- **Period and frequency:** <e.g. 2015-01-01 to 2024-12-31, daily>
- **Preprocessing:** <cleaning, missing values, adjustments, filters>
- **Known data issues:** <survivorship bias, gaps, look-ahead risk, ...>

## 3. Method
<Short description of the model and key formulas. Link to code in `src/`.>

## 4. Assumptions
- <e.g. returns are i.i.d.>
- <e.g. historical window is representative of the future>

## 5. Limitations
- <e.g. underestimates tail risk in regime changes>
- <e.g. not tested on illiquid assets>

## 6. Tests and validation
- **Unit tests:** <what `tests/` covers>
- **Validation / backtesting:** <method, e.g. Kupiec test, out-of-sample period>
- **Results:** <key metrics; link to notebook or figure>

## 7. Known failure modes
| Scenario | Effect | Mitigation |
|---|---|---|
| <e.g. volatility spike> | <e.g. VaR breaches cluster> | <e.g. use EWMA volatility> |

## 8. Change log
| Date | Version | Change |
|---|---|---|
| <YYYY-MM-DD> | 0.1.0 | Initial version |
