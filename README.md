# skincare-data-mining
Sephora 화장품 성분 기반 피부 고민 태그 분류 및 제품 추천 프로젝트

# 성분표 읽기 도우미

2026학년도 2학기 데이터마이닝 팀프로젝트 1팀

## 1. 프로젝트 개요

Sephora 스킨케어 제품 1,253개의 성분 데이터를 기반으로 
9가지 피부 고민 태그를 분류하고, 데이터마이닝 분석 결과를 
활용한 제품 탐색 및 비교 프로그램을 구현하였다.

## 2. 분석 방법

- 분석 도구: WEKA, Python
- 분류 알고리즘: ZeroR, NaiveBayes, Logistic, J48
- 평가 방법: 10-fold Cross Validation, 10회 반복
- 평가 지표: Accuracy, ROC Area
- 통계 분석: 95% 신뢰구간, ANOVA, Corrected Paired t-test
- 추가 분석: Learning Curve, 연관규칙 분석

## 3. 저장소 구성

| 폴더 | 내용 |
|---|---|
| data | 연관규칙 분석에 사용한 ARFF 데이터 |
| association_rules | 연관규칙 분석 코드 및 결과 |
| result | WEKA 분류 실험 결과 및 제품별 예측확률 |
| demo | 성분표 읽기 도우미 시연 프로그램 |

## 4. 주요 파일 설명

- exp_A.arff: 구성 A의 WEKA Experimenter 실험 결과 
  (9개 고민 × 4개 알고리즘 × 10-fold × 10회 반복)
- *_A_Logistic_pred.csv: 피부 고민별 제품 단위 예측 결과
- apriori_721_v5.py: 연관규칙 분석을 위한 Python 코드
- apriori_721_result_v5.xlsx: 연관규칙 분석 결과
- sephora_arff_v9_apriori.zip: 연관규칙 분석용 입력 데이터
- 고민별성분제품찾기_시연페이지.html: 시연 프로그램

## 5. 시연 프로그램

WEKA Logistic 분류 실험에서 산출한 예측확률을 
제품별 성분 점수 및 순위 결정에 활용하였다.

- 피부 고민별 제품 탐색
- 성분 점수 및 mL당 가격 기준 정렬
- 제품 비교
- 관련 성분 탐색
- 고민 태그가 없지만 예측 점수가 높은 제품 탐색
- 새로운 성분표 입력 및 분석

demo 폴더의 HTML 파일을 다운로드한 뒤 웹 브라우저에서 
실행할 수 있다. 별도의 데이터 파일이나 서버는 필요하지 않다.

성분 점수는 실제 피부 개선 효과가 아닌 판매처의 
피부 고민 태그와 성분 구성 간의 관계를 나타낸다.

## 6. AI 활용

분류 실험은 팀에서 WEKA를 사용하였고, 연관 규칙은 python으로 수행하였다.
시연 프로그램 구현에는 생성형 AI(Claude)를 활용하였다.

시연 프로그램에 표시되는 기존 제품별 예측확률은
WEKA 실험 결과를 기반으로 한다.

## 7. 데이터 출처 및 라이선스

- Dataset: Sephora Products and Skincare Reviews
- Author: Nady Inky
- Source: https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews
- License: CC BY 4.0
- License URL: https://creativecommons.org/licenses/by/4.0/

원본 데이터셋을 프로젝트 목적에 맞게 추출, 정제 및 가공하였다.
