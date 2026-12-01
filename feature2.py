from model_utils import get_conditions, predict_bikes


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