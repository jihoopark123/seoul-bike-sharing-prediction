
import pandas as pd
import joblib

# 학습된 모델 불러오기
model = joblib.load("bike_model_compressed.pkl")


def get_conditions():
    """날씨와 날짜 조건 입력"""

    print("\n[날씨 및 날짜 조건 입력]")

    conditions = {
        "Temperature(°C)": float(input("기온 (°C): ")),
        "Humidity(%)": float(input("습도 (%): ")),
        "Wind speed (m/s)": float(input("풍속 (m/s): ")),
        "Visibility (10m)": float(input("가시거리 (10m 단위): ")),
        "Dew point temperature(°C)": float(input("이슬점 온도 (°C): ")),
        "Solar Radiation (MJ/m2)": float(input("일사량 (MJ/m²): ")),
        "Rainfall(mm)": float(input("강수량 (mm): ")),
        "Snowfall (cm)": float(input("적설량 (cm): ")),
        "Month": int(input("월 (1~12): ")),
        "DayOfWeek": int(input("요일 (월요일 0 ~ 일요일 6): "))
    }

    conditions["Seasons"] = input(
        "계절 (Spring/Summer/Autumn/Winter): "
    ).strip().capitalize()

    conditions["Holiday"] = input(
        "공휴일 여부 (Holiday/No Holiday): "
    ).strip()

    conditions["Functioning Day"] = input(
        "운영 여부 (Yes/No): "
    ).strip().capitalize()

    return conditions


def make_input(hour, conditions):
    """모델 입력 데이터 생성"""

    input_data = pd.DataFrame(
        [[0] * len(model.feature_names_in_)],
        columns=model.feature_names_in_
    )

    input_data["Hour"] = hour

    for column, value in conditions.items():
        if column in input_data.columns:
            input_data[column] = value

    for category in ["Spring", "Summer", "Winter"]:
        column = f"Seasons_{category}"
        if column in input_data.columns:
            input_data[column] = int(
                conditions["Seasons"] == category
            )

    if "Holiday_No Holiday" in input_data.columns:
        input_data["Holiday_No Holiday"] = int(
            conditions["Holiday"] == "No Holiday"
        )

    if "Functioning Day_Yes" in input_data.columns:
        input_data["Functioning Day_Yes"] = int(
            conditions["Functioning Day"] == "Yes"
        )

    return input_data


def predict_bikes(hour, conditions):
    """자전거 대여량 예측"""

    data = make_input(hour, conditions)
    prediction = model.predict(data)[0]

    return max(0, round(prediction))


# 기능 1. 특정 시간 자전거 대여량 예측
def feature1():
    print("\n===== 기능 1. 자전거 대여량 예측 =====")

    hour = int(input("예측할 시간 (0~23): "))
    conditions = get_conditions()

    result = predict_bikes(hour, conditions)

    print(f"\n예상 자전거 대여량: {result}대")


# 기능 2. 두 조건의 자전거 대여량 비교
def feature2():
    print("\n===== 기능 2. 자전거 대여량 비교 =====")

    print("\n[첫 번째 조건]")
    hour1 = int(input("시간 (0~23): "))
    conditions1 = get_conditions()

    print("\n[두 번째 조건]")
    hour2 = int(input("시간 (0~23): "))
    conditions2 = get_conditions()

    result1 = predict_bikes(hour1, conditions1)
    result2 = predict_bikes(hour2, conditions2)

    print("\n===== 비교 결과 =====")
    print(f"첫 번째 조건: {result1}대")
    print(f"두 번째 조건: {result2}대")

    difference = abs(result1 - result2)
    print(f"예측 대여량 차이: {difference}대")

    if result1 > result2:
        print("첫 번째 조건의 예상 대여량이 더 많습니다.")
    elif result2 > result1:
        print("두 번째 조건의 예상 대여량이 더 많습니다.")
    else:
        print("두 조건의 예상 대여량이 같습니다.")


# 기능 3. 하루 시간대별 대여량 분석
def feature3():
    print("\n===== 기능 3. 시간대별 대여량 분석 =====")

    conditions = get_conditions()

    results = []

    for hour in range(24):
        result = predict_bikes(hour, conditions)
        results.append((hour, result))

    print("\n===== 시간대별 예측 결과 =====")

    for hour, result in results:
        print(f"{hour:02d}시: {result}대")

    busiest = max(results, key=lambda x: x[1])
    quietest = min(results, key=lambda x: x[1])

    print("\n===== 분석 결과 =====")
    print(f"예상 대여량이 가장 많은 시간: {busiest[0]}시 ({busiest[1]}대)")
    print(f"예상 대여량이 가장 적은 시간: {quietest[0]}시 ({quietest[1]}대)")


# 메인 메뉴
def main():

    while True:

        print("\n" + "=" * 45)
        print("       서울시 자전거 대여량 예측 서비스")
        print("=" * 45)

        print("1. 자전거 대여량 예측")
        print("2. 두 조건의 대여량 비교")
        print("3. 시간대별 대여량 분석")
        print("0. 프로그램 종료")

        choice = input("\n원하는 기능을 선택하세요: ")

        if choice == "1":
            feature1()

        elif choice == "2":
            feature2()

        elif choice == "3":
            feature3()

        elif choice == "0":
            print("서비스를 종료합니다.")
            break

        else:
            print("잘못된 입력입니다. 다시 선택하세요.")


if __name__ == "__main__":
    main()
