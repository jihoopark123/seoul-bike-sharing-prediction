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