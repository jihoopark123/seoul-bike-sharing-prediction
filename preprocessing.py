import pandas as pd

# 데이터 불러오기
df = pd.read_csv("data/SeoulBikeData.csv", encoding="unicode_escape")

# 날짜 데이터 변환
df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")

# 날짜에서 월, 요일 추출
df["Month"] = df["Date"].dt.month
df["DayOfWeek"] = df["Date"].dt.dayofweek

# 기존 날짜 열 제거
df = df.drop(columns=["Date"])

# 범주형 데이터 숫자 변환
df = pd.get_dummies(
    df,
    columns=["Seasons", "Holiday", "Functioning Day"],
    drop_first=True,
    dtype=int
)

# 전처리 데이터 저장
df.to_csv("data/processed_bike.csv", index=False)

print("전처리 완료!")
print("최종 데이터 크기:", df.shape)
print(df.head())