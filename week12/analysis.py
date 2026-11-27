
import pandas as pd
from pathlib import Path


def 정제(df):
    cleaned_df = df.copy()

    # 1. 점수가 비어 있는 행을 삭제한다.
    cleaned_df = cleaned_df.dropna(subset=["점수"]).copy()
    print(f"점수 결측 행 삭제 후: {len(cleaned_df)}행")

    # 2. 모든 열이 같은 중복 행을 삭제한다.
    cleaned_df = cleaned_df.drop_duplicates().copy()
    print(f"중복 행 삭제 후: {len(cleaned_df)}행")

    # 3. 반과 과목 값의 앞뒤 공백을 제거한다.
    cleaned_df["반"] = cleaned_df["반"].str.strip()
    cleaned_df["과목"] = cleaned_df["과목"].str.strip()
    print(f"공백 제거 후: {len(cleaned_df)}행")

    # 4. 점수가 0~100 범위를 벗어난 행을 삭제한다.
    cleaned_df = cleaned_df[cleaned_df["점수"].between(0, 100)].copy()
    print(f"점수 범위 정리 후: {len(cleaned_df)}행")

    return cleaned_df


# analysis.py와 같은 폴더에 있는 CSV 파일을 읽는다.
csv_path = Path(__file__).resolve().parent / "scores_2026.csv"
df = pd.read_csv(csv_path)

# 데이터 정제
df = 정제(df)

# 정제 후 반과 과목의 고유값을 출력한다.
print("반:", sorted(df["반"].unique()))
print("과목:", sorted(df["과목"].unique()))

# 과목이 수학인 행만 남긴다.
math_df = df[df["과목"] == "수학"].copy()
print(f"수학 과목 필터링 후: {len(math_df)}행")

# 전체 과목 데이터에서 반별 점수 평균을 계산한다.
class_average = df.groupby("반")["점수"].mean()
print("반별 점수 평균:")
print(class_average)

# 전체 과목 데이터에서 과목과 반별 점수 평균을 계산한다.
subject_class_average = df.groupby(["과목", "반"])["점수"].mean()
print("과목·반별 점수 평균:")
print(subject_class_average)

# 반별 점수 개수, 평균, 중앙값, 최댓값을 계산하고 소수 둘째 자리까지 반올림한다.
class_statistics = df.groupby("반").agg(
    개수=("점수", "count"),
    평균=("점수", "mean"),
    중앙값=("점수", "median"),
    최댓값=("점수", "max"),
).round(2)
print("반별 점수 통계:")
print(class_statistics)

