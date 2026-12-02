# 서울시 자전거 대여량 예측 서비스

## 1. 프로젝트 소개
서울시 공공 자전거 대여 데이터를 활용하여 기상 조건과 날짜 및 시간에 따른 자전거 대여량을 예측하는 머신러닝 프로젝트입니다.

## 2. 주요 기능
1. **자전거 대여량 예측:** 특정 시간과 기상 조건을 입력하면 예상 대여량을 예측합니다.
2. **두 조건 비교:** 서로 다른 두 조건의 예상 대여량을 비교합니다.
3. **시간대별 분석:** 하루 24시간의 예상 대여량을 분석하고 가장 대여량이 많은 시간과 적은 시간을 알려줍니다.

## 3. 사용 데이터
- 데이터셋: Seoul Bike Sharing Demand
- 데이터 출처: UCI Machine Learning Repository
- 데이터 규모: 8,760개 관측치
- 예측 대상: Rented Bike Count

## 4. 사용 기술
- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Miniconda

## 5. 머신러닝 모델
## 모델 학습 및 평가

본 프로젝트에서는 Random Forest, Extra Trees, Gradient Boosting 알고리즘의 성능을 비교하고, 교차검증 결과를 바탕으로 Extra Trees 모델을 선정하였다.

이후 RandomizedSearchCV를 활용하여 하이퍼파라미터를 튜닝하였다.

### 최적 하이퍼파라미터
- n_estimators: 500
- max_depth: None
- min_samples_split: 2
- min_samples_leaf: 1
- max_features: 1.0

### 최종 모델 평가 결과
- 튜닝 교차검증 R²: 0.9359
- 테스트 R²: 0.9394
- MAE: 87.20
- RMSE: 158.91

최종 모델은 Joblib을 이용해 압축 저장하였으며, 별도의 서비스 프로그램에서 불러와 사용한다.
## 6. 실행 방법

필요한 라이브러리를 설치합니다.

```bash
pip install -r requirements.txt
```

프로그램을 실행합니다.

```bash
python app.py
```

## 7. 프로젝트 파일 구성
- `app.py`: 메인 메뉴 및 서비스 실행
- `feature1.py`: 자전거 대여량 예측
- `feature2.py`: 두 조건의 대여량 비교
- `feature3.py`: 시간대별 대여량 분석
- `model_utils.py`: 모델 로딩 및 공통 예측 함수
- `preprocessing.py`: 데이터 전처리
- `train_model.py`: 모델 학습 및 평가
- `bike_model_compressed.pkl`: 학습된 모델
- `data/`: 원본 및 전처리 데이터