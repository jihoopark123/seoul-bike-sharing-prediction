
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. 데이터 불러오기
df = pd.read_csv(
    "data/SeoulBikeData.csv",
    encoding="unicode_escape",
    sep=None,
    engine="python"
)

# 2. 그래프 저장 폴더 생성
os.makedirs("eda_results", exist_ok=True)

print("===== 데이터 기본 정보 =====")
print("데이터 크기:", df.shape)
print("\n결측치 개수:")
print(df.isnull().sum().sum())

# 3. 시간대별 평균 자전거 대여량
hourly = df.groupby("Hour")["Rented Bike Count"].mean()

print("\n===== 시간대별 평균 대여량 =====")
print(hourly.round(2))
print("평균 대여량이 가장 높은 시간:", hourly.idxmax(), "시")
print("평균 대여량이 가장 낮은 시간:", hourly.idxmin(), "시")

plt.figure(figsize=(10, 5))
hourly.plot(kind="line", marker="o")
plt.title("Average Bike Rentals by Hour")
plt.xlabel("Hour")
plt.ylabel("Average Rented Bike Count")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()
plt.savefig("eda_results/hourly_rentals.png")
plt.close()

# 4. 계절별 평균 자전거 대여량
seasonal = df.groupby("Seasons")["Rented Bike Count"].mean()

print("\n===== 계절별 평균 대여량 =====")
print(seasonal.round(2))
print("평균 대여량이 가장 높은 계절:", seasonal.idxmax())

plt.figure(figsize=(8, 5))
seasonal.plot(kind="bar")
plt.title("Average Bike Rentals by Season")
plt.xlabel("Season")
plt.ylabel("Average Rented Bike Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("eda_results/seasonal_rentals.png")
plt.close()

# 5. 기온과 자전거 대여량의 관계
temperature = df["Temperature(°C)"]
rentals = df["Rented Bike Count"]

correlation = temperature.corr(rentals)

print("\n===== 기온과 대여량의 상관관계 =====")
print("상관계수:", round(correlation, 3))

plt.figure(figsize=(8, 5))
plt.scatter(temperature, rentals, alpha=0.3)
plt.title("Temperature and Bike Rentals")
plt.xlabel("Temperature (°C)")
plt.ylabel("Rented Bike Count")
plt.tight_layout()
plt.savefig("eda_results/temperature_rentals.png")
plt.close()

print("\nEDA 분석 및 그래프 저장 완료!")
print("저장 위치: eda_results 폴더")
