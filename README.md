# iShares Euro Corporate Bond ETF: Performance & Tracking Analysis

## Notebook

The full analysis and visualisations are available in the notebook below:

- [Full Project Notebook](notebooks/project.ipynb)

## Background

- Exchange Traded Funds (ETFs) are investment vehicles designed to replicate the performance of a market index or benchmark.

- Although ETFs are passive products, portfolio managers actively manage rebalancing, cash flows and corporate actions to minimise deviations from benchmark returns.

- This project evaluates the replication efficiency of the iShares Core € Corporate Bond UCITS ETF relative to the Bloomberg Euro Corporate Bond Index using tracking difference and tracking error analysis.


## Overview

- The ETF tracks the benchmark closely across the full sample period and captures major fixed-income market trends including the sharp rally in late 2023.

- Tracking difference analysis isolates the structural performance drag caused by management fees and replication frictions.

- Active return analysis evaluates whether replication deviations remain tightly centred around zero.

- Rolling annualised tracking error measures the stability of day-to-day benchmark replication.

### Funds Rolling Tracking Error

![Tracking Error](assets/rolling_tracking_error.png)


## Replication Framework

### Tracking Difference

Tracking Difference measures the cumulative return gap between the ETF and benchmark.

$$
TD_t = R_t^{ETF} - R_t^{Index}
$$

### Active Returns

Active returns measure short-term deviations between ETF and benchmark returns.

$$
AR_t = r_t^{ETF} - r_t^{Index}
$$


### Tracking Error

Tracking Error measures the volatility of active returns.

$$
TE = \sigma(AR_t) \times \sqrt{252}
$$



## Results

- Total tracking difference measured -0.19 pp over the sample period.

- Expected net drag measured -0.21 pp after accounting for securities lending revenue.

- Full-period annualised tracking error measured 0.21 pp which confirms highly stable benchmark replication.

- Daily active returns form a tight normal distribution centred near zero with most observations contained within ±0.02 pp.

- Results indicate limited replication dispersion and no evidence of persistent structural bias.


## Methodology

- ETF and benchmark return series are aligned on common trading dates.

- Price series are cleaned and rebased to 100 for cumulative performance comparison.

- Tracking difference is calculated using rebased cumulative returns.

- Active returns are calculated using daily ETF and benchmark return differences.

- Rolling 30-day and 60-day tracking error metrics are annualised using a 252 trading day convention.


## Key Takeaways
- The ETF demonstrates highly efficient benchmark replication across the observed period.

- Tracking difference remains consistent with expected implementation costs and management fees.

- Securities lending revenue partially offsets structural fee drag.

- Rolling tracking error remains low and stable across the full sample window.

- The analysis confirms that the ETF provides efficient exposure to Euro investment-grade corporate credit with minimal benchmark deviation.

## Data

### ETF

- iShares Core € Corporate Bond UCITS ETF.
- Official ETF data sourced from iShares.

### Benchmark

- Bloomberg Euro Corporate Bond Index.
- Official benchmark methodology sourced from Bloomberg.

### Sample Period

- May 2023 to May 2026.


## Project Structure

```text
├── assets/
│   ├── active_return_distribution.png
│   ├── cumulative_returns.png
│   ├── rolling_tracking_error.png
│   └── tracking_difference.png
├── data/
│   ├── processed/
│   │   └── cleaned_data.csv
│   └── raw/
│       └── etf_data.csv
├── notebooks/
│   └── project.ipynb
├── scripts/
│   ├── common.py
│   └── data_processing.py
├── requirements.txt
└── README.md
```

## Tools
- Pandas for data manipulation and preprocessing.
- NumPy for numerical calculations.
- Matplotlib and seaborn for visualisation.

## Usage

Install dependencies:

```text
pip install -r requirements.txt
```

Run the data processing pipeline:

```text
python scripts/data_processing.py
```

Open the notebook and run all cells:

```text
notebooks/notebook.ipynb
```

This reproduces:

- Cumulative return analysis.
- Tracking difference analysis.
- Active return distributions.
- Rolling tracking error metrics.

## Sources
- ETF data and fund information: https://www.ishares.com/uk/individual/en/products/290619/ishares-core-corp-bond-ucits-etf#/

- Bloomberg benchmark factsheet: https://assets.bbhub.io/professional/sites/27/Euro-Corporate-Index.pdf