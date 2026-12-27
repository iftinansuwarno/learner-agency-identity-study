import re
from pathlib import Path
import numpy as np
import pandas as pd

VALID_MBTI = {
    "INTJ", "INTP", "ENTJ", "ENTP", "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ", "ISTP", "ISFP", "ESTP", "ESFP",
}
INTROVERT_TYPES = {"INTJ", "INTP", "INFJ", "INFP", "ISTJ", "ISFJ", "ISTP", "ISFP"}
EXTROVERT_TYPES = {"ENTJ", "ENTP", "ENFJ", "ENFP", "ESTJ", "ESFJ", "ESTP", "ESFP"}


def clean_mbti(val) -> str | float:
    if pd.isna(val):
        return np.nan
    letters = re.sub(r"[^A-Za-z]", "", str(val)).upper()
    if len(letters) > 4 and letters[:4] in VALID_MBTI:
        letters = letters[:4]
    return letters if letters in VALID_MBTI else f"UNMAPPED:{letters}"


def parse_max_lang_count(val) -> float:
    if pd.isna(val):
        return np.nan
    nums = [int(x) for x in re.findall(r"\d+", str(val))]
    return float(max(nums)) if nums else np.nan


def clean_duration(val) -> str | float:
    if pd.isna(val):
        return np.nan
    text = str(val).lower()
    if "more than 3" in text:
        return "More than 3 years"
    if "1-3" in text:
        return "1-3 years"
    if "less than 1" in text:
        return "Less than 1 year"
    return str(val).strip()


def main() -> None:
    raw_path = Path("data/raw/survey_responses_anonymized.csv")
    out_path = Path("data/processed/survey_cleaned.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(raw_path)
    likert_cols = list(df.columns[4:])

    cleaned = pd.DataFrame({
        "respondent_id": [f"R{i + 1:02d}" for i in range(len(df))],
        "survey_date": pd.to_datetime(df.iloc[:, 0], errors="coerce").dt.strftime("%Y-%m-%d"),
        "mbti_clean": df.iloc[:, 1].apply(clean_mbti),
        "languages_max_count": df.iloc[:, 2].apply(parse_max_lang_count),
        "duration_clean": df.iloc[:, 3].apply(clean_duration),
        "agency_seek_use": pd.to_numeric(df[likert_cols[0]], errors="coerce"),
        "agency_independent_decisions": pd.to_numeric(df[likert_cols[1]], errors="coerce"),
        "personality_influences_active": pd.to_numeric(df[likert_cols[2]], errors="coerce"),
        "identity_language_part": pd.to_numeric(df[likert_cols[3]], errors="coerce"),
        "identity_cultural_connection": pd.to_numeric(df[likert_cols[4]], errors="coerce"),
    })

    cleaned["attitude_type"] = np.where(
        cleaned["mbti_clean"].isin(INTROVERT_TYPES),
        "Introvert (I)",
        np.where(cleaned["mbti_clean"].isin(EXTROVERT_TYPES), "Extrovert (E)", "Other/Missing"),
    )
    cleaned["agency_mean"] = cleaned[["agency_seek_use", "agency_independent_decisions"]].mean(axis=1)
    cleaned["identity_mean"] = cleaned[["identity_language_part", "identity_cultural_connection"]].mean(axis=1)

    cleaned.to_csv(out_path, index=False)
    print(f"Saved {len(cleaned)} rows to {out_path}")
    print(cleaned.groupby("attitude_type")[["agency_mean", "identity_mean"]].mean().round(2))


if __name__ == "__main__":
    main()
