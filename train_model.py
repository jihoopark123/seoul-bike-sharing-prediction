import pandas as pd
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer

# 데이터 불러오기
df = pd.read_csv("data/processed_bike.csv")

# 입력 변수와 정답 변수 분리
X = df.drop(columns=["Rented Bike Count"])
y = df["Rented Bike Count"]

# 학습용 / 테스트용 데이터 분리
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 비교할 모델
models = {
    "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1),
    "Extra Trees": ExtraTreesRegressor(n_estimators=200, random_state=42, n_jobs=-1),
    "Gradient Boosting": GradientBoostingRegressor(n_estimators=200, random_state=42)
}

best_model = None
best_score = -float("inf")
best_name = ""

# 모델 학습 및 평가
for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    score = r2_score(y_test, predictions)
    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(y_test, predictions) ** 0.5

    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="r2")

    print(f"\n===== {name} =====")
    print(f"테스트 R²: {score:.4f}")
    print(f"평균 절대 오차: {mae:.2f}")
    print(f"평균 제곱근 오차: {rmse:.2f}")
    print(f"5-Fold 교차검증 평균 R²: {cv_scores.mean():.4f}")

    if score > best_score:
        best_score = score
        best_model = model
        best_name = name

# 최종 모델 저장
joblib.dump(best_model, "bike_model.pkl")

print("\n===== 최종 모델 =====")
print("선택된 모델:", best_name)
print(f"최종 테스트 R²: {best_score:.4f}")
print("모델 저장 완료!")