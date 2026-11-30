# Blood Pressure in U.S. Adults: A Statistical Analysis of NHANES Data

> **Status:** in progress

A statistical analysis of blood pressure in U.S. adults using public health data from the
National Health and Nutrition Examination Survey (NHANES), August 2021 – August 2023.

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
2. **Inference.** Does mean systolic blood pressure increase with smoking intensity
   (non-smokers, occasional smokers, daily smokers)?
3. **Linear regression.** How much of the variation in systolic blood pressure is explained by
   age, BMI and sex?
4. **Logistic regression.** Can hypertension be classified from age, BMI, sex and smoking
   status?

## Data

Source: NHANES August 2021 – August 2023, Centers for Disease Control and Prevention (CDC),
National Center for Health Statistics (NCHS).

| File | Content |
|---|---|
| `DEMO_L` | Demographics (age, sex) |
| `BMX_L` | Body measures (BMI) |
| `BPXO_L` | Blood pressure, three oscillometric readings |
| `SMQ_L` | Smoking questionnaire |
| `BPQ_L` | Blood pressure and cholesterol questionnaire |
| `COT_L` | Serum cotinine, an objective biomarker of nicotine exposure |

The raw data files are **not stored in this repository**. They are downloaded directly from the
CDC website by a script (see [Setup](#setup)).

## Methodological notes

- **Observational data.** Associations found in this analysis do not imply causation.
- **Survey design.** NHANES uses a complex, multistage sampling design. Unless stated
  otherwise, results describe the analysed sample and are not weighted estimates for the U.S.
  population.
- **Blood pressure value.** Systolic and diastolic blood pressure are the mean of the
  2nd and 3rd readings; participants without both readings are excluded.
- **Hypertension definition.** The definition used is stated explicitly in the notebook.
- **Not medical advice.** This project is a statistical exercise and does not provide clinical
  guidance.

## Project structure

```
nhanes-blood-pressure-analysis/
├── notebooks/        # Analysis notebook
├── scripts/          # Data download script
├── data/             # Downloaded data (not tracked by Git)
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

## Data citation

Centers for Disease Control and Prevention (CDC). National Center for Health Statistics (NCHS).
National Health and Nutrition Examination Survey Data. Hyattsville, MD: U.S. Department of
Health and Human Services, Centers for Disease Control and Prevention, 2021–2023.
https://wwwn.cdc.gov/nchs/nhanes/

Use of NHANES data is subject to the
[NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html): the data
may be used for statistical analysis only, and no attempt may be made to identify any
individual.

## Author

Alessandro Benevelli — B.Sc. Computer Science student, Open Institute of Technology (OPIT)
