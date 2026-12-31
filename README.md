# Blood Pressure in U.S. Adults: A Statistical Analysis of NHANES Data

> **Status:** in progress

A statistical analysis of blood pressure in U.S. adults using public health data from the
National Health and Nutrition Examination Survey (NHANES), August 2021 to August 2023.

The project applies probability, statistical inference, linear algebra and regression to real
clinical measurements. Each method is presented in three steps:

1. **The mathematics**, derived explicitly.
2. **A from-scratch implementation** in NumPy.
3. **A check against a standard library** (SciPy or scikit-learn), followed by an interpretation
   of the results and their limits.

## Context

This is a personal project that applies the topics of the course COMP-2001 Foundational Mathematics (B.Sc. Computer Science, Open Institute of Technology) to real public health data: probability, statistical inference, linear algebra and regression.

## Tools

- **Python** with **Jupyter** notebooks
- **pandas** for loading, merging and cleaning the NHANES files
- **NumPy** for the from-scratch implementations (linear algebra, gradient descent)
- **SciPy** for statistical distributions, confidence intervals and hypothesis tests
- **Matplotlib** for visualizations
- **scikit-learn** for checking the from-scratch models against standard implementations

## Research questions

1. **Probability.** How does the probability of hypertension change between adults with
   obesity (BMI ≥ 30) and adults with a normal BMI?
2. **Inference.** Is mean systolic blood pressure higher in active nicotine users, identified by
   serum cotinine, than in non-exposed adults of the same age?
3. **Linear regression.** How much of the variation in systolic blood pressure is explained by
   age, BMI, sex, race and Hispanic origin, nicotine exposure and antihypertensive medication?
4. **Logistic regression.** Can hypertension be classified from age, BMI, sex, race and Hispanic
   origin and nicotine exposure?

## Notebooks and results

| Notebook | Content | Status |
|---|---|---|
| [`01_data_exploration`](notebooks/01_data_exploration.ipynb) | Data cleaning, exploration and final sample | Completed |
| [`02_probability`](notebooks/02_probability.ipynb) | Research question 1 | Completed |
| Statistical inference | Research question 2 | Planned |
| Linear regression | Research question 3 | Planned |
| Logistic regression | Research question 4 | Planned |

**Research question 1.** In the analysed sample, the probability of hypertension is 65.6% among
adults with obesity and 36.8% among adults with a normal BMI (relative risk 1.8, odds ratio 3.3).
The estimates are unweighted and not adjusted for age.

## Data

Source: NHANES August 2021 to August 2023, Centers for Disease Control and Prevention (CDC),
National Center for Health Statistics (NCHS).

| File | Content |
|---|---|
| `DEMO_L` | Demographics (age, sex, race and Hispanic origin) |
| `BMX_L` | Body measures (BMI) |
| `BPXO_L` | Blood pressure, three oscillometric readings |
| `SMQ_L` | Smoking questionnaire |
| `BPQ_L` | Blood pressure and cholesterol questionnaire |
| `COT_L` | Serum cotinine, an objective biomarker of nicotine exposure |

The official NHANES codebooks of these files are available in [`docs/codebooks/`](docs/codebooks/).

The data files are **not stored in this repository**. The raw files are downloaded directly from
the CDC website by a script (see [Setup](#setup)). The clean dataset
(`data/processed/analysis_sample.csv`) is created by running `notebooks/01_data_exploration.ipynb`.

## Methodological notes

- **Observational data.** Associations found in this analysis do not imply causation.
- **Survey design.** NHANES uses a complex, multistage sampling design. Unless stated
  otherwise, results describe the analysed sample and are not weighted estimates for the U.S.
  population.
- **Blood pressure value.** Systolic and diastolic blood pressure are the mean of the
  2nd and 3rd readings; participants without both readings are excluded.
- **Nicotine exposure.** Self-reported smoking status is checked against serum cotinine. Two
  groups are compared: non-exposed participants (cotinine ≤ 0.1 ng/mL) and active nicotine users
  (cotinine > 20 ng/mL); participants in between or without a cotinine value are
  excluded from the final sample.
- **Antihypertensive medication.** Treated participants are kept in the analysis, except those
  with very high values (see Final sample). Medication is included as a variable in the regression
  models, with a sensitivity analysis on untreated participants.
- **Hypertension definition.** A participant is classified as hypertensive if mean systolic blood
  pressure is 130 mmHg or higher, or mean diastolic blood pressure is 80 mmHg or higher (2017
  ACC/AHA thresholds), or if antihypertensive medication is taken.
- **Race and Hispanic origin.** The variable (`RIDRETH3`) is included in the regression models as
  five dummy variables, with Non-Hispanic White as the reference category.
- **Final sample.** The final sample has 4,921 adults. 22 participants with systolic blood pressure
  of 180 mmHg or higher despite antihypertensive medication are excluded, because they are
  suspected of not having taken it on the day of the measurement. This is an assumption, documented
  in the notebook.
- **Not medical advice.** This project is a statistical exercise and does not provide clinical
  guidance.

## Project structure

```
nhanes-blood-pressure-analysis/
├── docs/codebooks/   # Official NHANES codebooks (PDF)
├── notebooks/        # Analysis notebooks
├── scripts/          # Data download script
├── data/             # Raw and processed data (not tracked by Git)
├── requirements.txt  # Pinned Python dependencies
└── README.md
```

## Setup

Requires Python 3.12 or later.

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Download the NHANES data files (about 6 MB) into `data/raw/`:

```bash
python scripts/download_data.py
```

Run the notebooks in numerical order. The first one creates the clean dataset used by the others:

```bash
jupyter lab
```

## Data citation

Centers for Disease Control and Prevention (CDC). National Center for Health Statistics (NCHS).
National Health and Nutrition Examination Survey Data. Hyattsville, MD: U.S. Department of
Health and Human Services, Centers for Disease Control and Prevention, 2021-2023.
https://wwwn.cdc.gov/nchs/nhanes/

Use of NHANES data is subject to the
[NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html): the data
may be used for statistical analysis only, and no attempt may be made to identify any
individual.

## Author

Alessandro Benevelli, B.Sc. Computer Science student, Open Institute of Technology (OPIT)
