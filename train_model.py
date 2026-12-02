
import pandas as pd
import joblib

from sklearn.model_selection import (
    train_test_split,
    cross_val_score,
    RandomizedSearchCV
)
from sklearn.ensemble import (
    RandomForestRegressor,
    ExtraTreesRegressor,
    GradientBoostingRegressor
)
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

# 1. 데이터 불러오기
df = pd.read_csv("data/processed_bike.csv")

X = df.drop(columns=["Rented Bike Count"])
y = df["Rented Bike Count"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 2. 세 가지 알고리즘 비교
models = {
    "Random Forest": RandomForestRegressor(
        n_estimators=200, random_state=42, n_jobs=-1
    ),
    "Extra Trees": ExtraTreesRegressor(
        n_estimators=200, random_state=42, n_jobs=-1
    ),
    "Gradient Boosting": GradientBoostingRegressor(
        n_estimators=200, random_state=42
    )
}

best_model = None
best_score = -float("inf")
best_name = ""

print("===== 알고리즘 비교 =====")

for name, model in models.items():
    cv_scores = cross_val_score(
        model, X_train, y_train, cv=5, scoring="r2"
    )

    mean_score = cv_scores.mean()

    print(f"\n모델: {name}")
    print(f"교차검증 평균 R²: {mean_score:.4f}")

    if mean_score > best_score:
        best_score = mean_score
        best_model = model
        best_name = name

print("\n선택된 모델:", best_name)

# 3. Extra Trees 하이퍼파라미터 튜닝
print("\n===== 하이퍼파라미터 튜닝 =====")

if best_name == "Extra Trees":
    tuning_model = ExtraTreesRegressor(
        random_state=42, n_jobs=1
    )
else:
    tuning_model = ExtraTreesRegressor(
        random_state=42, n_jobs=1
    )

param_dist = {
    "n_estimators": [200, 300, 500],
    "max_depth": [None, 20, 30],
    "min_samples_split": [2, 5, 10],
    "min_samples_leaf": [1, 2, 4],
    "max_features": [0.8, 1.0]
}

search = RandomizedSearchCV(
    estimator=tuning_model,
    param_distributions=param_dist,
    n_iter=10,
    cv=3,
    scoring="r2",
    n_jobs=-1,
    random_state=42,
    verbose=1
)

search.fit(X_train, y_train)

best_model = search.best_estimator_
best_model.set_params(n_jobs=-1)

print("\n최적 하이퍼파라미터:")
print(search.best_params_)
print(f"튜닝 교차검증 R²: {search.best_score_:.4f}")

# 4. 최종 테스트 평가
predictions = best_model.predict(X_test)

r2 = r2_score(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5

print("\n===== 최종 모델 평가 =====")
print(f"테스트 R²: {r2:.4f}")
print(f"평균 절대 오차(MAE): {mae:.2f}")
print(f"평균 제곱근 오차(RMSE): {rmse:.2f}")

# 5. 최종 모델 저장
joblib.dump(
    best_model,
    "bike_model_compressed.pkl",
    compress=3
)

print("\n최종 모델 저장 완료!")
