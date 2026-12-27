# Learner Agency & Identity in Language Learning

An exploratory mini-research study examining how learners' self-reported personality types (MBTI) and multilingual backgrounds relate to their sense of **agency** and **identity** in language learning.

## Overview

- **Sample size:** `n = 43` respondents (anonymized as `R01`–`R43`)
- **Instrument:** Google Forms survey with demographic/language-background items and 5 Likert-scale items (`1–5`)
- **Focus:** Self-directed learning behaviors (*agency*), perceived role of personality, and language as part of cultural identity

## Repository Structure

```text
learner-agency-identity-study/
├── data/
│   └── processed/
│       └── survey_cleaned.csv   # Anonymized & cleaned dataset (n = 43)
├── scripts/
│   └── clean_and_analyze.py     # Data cleaning, MBTI normalization & summary script
└── README.md
```

## Key Findings (Descriptive Summary)

After standardizing MBTI entries (case-folding, removing hidden whitespace, stripping suffixes like `-T`), respondents were grouped into **Introvert (I)** (`n = 22`), **Extrovert (E)** (`n = 16`), and **Other/Missing** (`n = 5`).

| Group | `agency_seek_use` (1–5) | `agency_independent_decisions` (1–5) | `agency_mean` | `identity_mean` |
| --- | :---: | :---: | :---: | :---: |
| **Introvert (I)** | 3.77 | 4.27 | **4.02** | **4.14** |
| **Extrovert (E)** | 3.94 | 3.94 | **3.94** | **3.91** |
| **Other/Missing** | 2.40 | 3.60 | **3.00** | **3.20** |

- **Multilingual background:** Most respondents speak **2 languages** (`n = 23`) or **3 languages** (`n = 19`, taking the max value for multi-select `"2;3"`), and **32** have studied a foreign language for more than 3 years.
- **Learning design takeaway:** Overall scores for independent decision-making (`4.07`) are higher than actively seeking daily-life opportunities to use the language (`3.67`), suggesting learners benefit from low-friction, scaffolded speaking/practice prompts.

## Data Cleaning & Limitations

- **Anonymization:** Raw timestamps were converted to date-only (`survey_date`), and respondents were assigned synthetic IDs (`R01`–`R43`).
- **MBTI standardization:** Two entries could not be mapped to standard 4-letter types (`UNMAPPED:I`, `UNMAPPED:INSJ`) and three were blank; all five are grouped under `Other/Missing`.
- **Missing values:** The two identity items (`identity_language_part`, `identity_cultural_connection`) have 4 and 5 missing responses respectively, as they were likely added after initial responses started.
- **Scope:** Because the sample is small (`n = 43`) and MBTI is self-reported, findings are exploratory and descriptive rather than inferential.

## How to Reproduce

```bash
pip install pandas numpy
python scripts/clean_and_analyze.py
```

## Related Project

- [SlangCritic-ID](https://github.com/iftinansuwarno/slang-critic-id) — Automated diagnostic evaluation framework for AU-to-ID slang localization using Gemini API, Pydantic schemas, and GitHub Actions.
