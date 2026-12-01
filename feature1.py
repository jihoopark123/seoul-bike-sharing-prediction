from model_utils import get_conditions, predict_bikes


def feature1():
    print("\n===== 기능 1. 자전거 대여량 예측 =====")

    hour = int(input("예측할 시간 (0~23): "))
    conditions = get_conditions()

    result = predict_bikes(hour, conditions)

    print(f"\n예상 자전거 대여량: {result}대")