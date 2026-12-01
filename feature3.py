from model_utils import get_conditions, predict_bikes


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