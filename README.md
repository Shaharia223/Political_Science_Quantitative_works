# Political Science Quantitative Works

A collection of reproducible quantitative analyses, data visualizations, and empirical research scripts in Political Science, implemented in **R** and **Python**.

---

## Repository Contents

| File | Language | Description |
| :--- | :--- | :--- |
| [`bd_vdem_south_asia.R`](./bd_vdem_south_asia.R) | R | Analyzes Electoral Democracy Index trends (`v2x_polyarchy` and confidence bounds `codelow`/`codehigh`) across South Asian countries—Afghanistan, Bangladesh, Bhutan, India, Maldives, Nepal, Pakistan, and Sri Lanka—using the V-Dem Country-Year Core dataset. |
| [`milex_analysis.py`](./milex_analysis.py) | Python | Empirical analysis and visualization of military expenditure trends using data from the SIPRI Military Expenditure Database. |
| [`milex_democracy_collage.py`](./milex_democracy_collage.py) | Python | Combines military expenditure metrics and democracy indicators into a comparative visual collage. |

---

## Data Sources

* **[V-Dem (Varieties of Democracy)](https://www.v-dem.net/):** Country-Year Core dataset for electoral democracy indices.
* **[SIPRI (Stockholm International Peace Research Institute)](https://www.sipri.org/databases/milex):** Military Expenditure Database for cross-national defense spending figures.

*(Note: Raw datasets are not hosted directly in this repository due to size/licensing. Download them from the respective sources above before running the scripts.)*

---

## Getting Started

### Prerequisites

* **R** (≥ 4.0) with standard data manipulation and plotting libraries (e.g., `tidyverse`, `ggplot2`).
* **Python** (≥ 3.9) with standard data science libraries (e.g., `pandas`, `matplotlib`, `seaborn`).

### Running the Scripts

1. Clone this repository:
   ```bash
   git clone [https://github.com/Shaharia223/Political_Science_Quantitative_works.git](https://github.com/Shaharia223/Political_Science_Quantitative_works.git)
   cd Political_Science_Quantitative_works
