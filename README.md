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

## 3. 저장소 구성 및 파일 설명

### data/
- sephora_arff_v9_apriori.zip
  - 9개 피부 고민별 연관규칙 분석용 입력 데이터

### association_rules/
- apriori_721_v5.py
  - 단일 및 복수 성분 연관규칙 분석 코드
  - Fisher 정확검정 및 BH 보정 수행
- apriori_721_result_v5.xlsx
  - 피부 고민별 연관규칙 분석 결과

### result/
- exp_A.arff
  - WEKA Experimenter 원본 분류 실험 결과
  - 9개 고민 × 4개 알고리즘 × 10-fold × 10회 반복
  - 총 3,600개 평가 기록
- *_A_Logistic_pred.csv (9개 파일)
  - 피부 고민별 Logistic 예측 결과
  - 제품별 예측확률 및 실제 클래스 정보
  - 시연 프로그램의 성분 점수 산출에 활용

### demo/
- 고민별성분제품찾기_시연페이지.html
  - 데이터마이닝 분석 결과를 활용한 시연 프로그램
  - 제품 데이터와 분석 결과가 내장되어 있으며,
    다운로드 후 웹 브라우저에서 실행 가능

## 4. 시연 프로그램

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

## 5. AI 활용

분류 실험은 팀에서 WEKA를 사용하였고, 연관 규칙은 python으로 수행하였다.
시연 프로그램 구현에는 생성형 AI(Claude)를 활용하였다.

시연 프로그램에 표시되는 기존 제품별 예측확률은
WEKA 실험 결과를 기반으로 한다.

## 6. 데이터 출처 및 라이선스

- Dataset: Sephora Products and Skincare Reviews
- Author: Nady Inky
- Source: https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews
- License: CC BY 4.0
- License URL: https://creativecommons.org/licenses/by/4.0/

원본 데이터셋을 프로젝트 목적에 맞게 추출, 정제 및 가공하였다.
