from pathlib import Path

import pandas as pd


def 정제(df):
    """성적표의 복사본을 정리하고 각 단계의 행 수를 출력한다."""
    결과 = df.copy()
    print("시작", len(결과))

    # 점수가 비어 있는 행을 제외한다.
    결과 = 결과.dropna(subset=["점수"])
    print("빈 점수 제거 후", len(결과))

    # 모든 열이 같은 행은 처음 한 행만 남긴다.
    결과 = 결과.drop_duplicates().copy()
    print("중복 제거 후", len(결과))

    # 반과 과목 이름의 앞뒤 공백을 지운다.
    결과["반"] = 결과["반"].str.strip()
    결과["과목"] = 결과["과목"].str.strip()
    print("공백 정리 후", len(결과))

    # 0점부터 100점까지의 정수 점수만 남긴다.
    점수 = pd.to_numeric(결과["점수"], errors="coerce")
    유효 = 점수.between(0, 100) & 점수.mod(1).eq(0)
    결과 = 결과.loc[유효].copy()
    결과["점수"] = 점수.loc[유효].astype(int)
    print("점수 범위 확인 후", len(결과))
    return 결과


def 반별평균(df):
    """반별 통계표를 출력하고 반 이름을 인덱스로 하는 평균 Series를 반환한다."""
    통계 = df.groupby("반")["점수"].agg(
        개수="count", 평균="mean", 중앙값="median", 최댓값="max"
    ).round(2)
    print(통계.to_string(float_format="{:.2f}".format))
    return 통계["평균"]


def main():
    # 실행 위치에 관계없이 이 코드와 같은 폴더의 CSV를 읽는다.
    폴더 = Path(__file__).resolve().parent
    원본 = pd.read_csv(폴더 / "scores_2026.csv", dtype={"학번": str})
    print("원본 행과 열", 원본.shape)
    print("빈 점수", 원본["점수"].isna().sum(), "/ 중복", 원본.duplicated().sum())
    print("원본 반 이름", 원본["반"].unique().tolist())
    print("원본 과목 이름", 원본["과목"].unique().tolist())
    print("원본 점수 범위", 원본["점수"].min(), "~", 원본["점수"].max())
    성적 = 정제(원본)

    수학 = 성적[성적["과목"] == "수학"]
    고득점 = 성적[(성적["반"] == "1반") & (성적["점수"] >= 90)]
    print("\n수학 행 수", len(수학))
    print("1반 90점 이상 행 수", len(고득점))

    print("\n반별 통계")
    반별평균(성적)
    print("\n과목별 두 반의 평균")
    과목평균 = 성적.groupby(["과목", "반"])["점수"].mean().unstack()
    print(과목평균.round(2).to_string(float_format="{:.2f}".format))
    print("\n과목별 두 반의 인원")
    print(성적.groupby(["과목", "반"]).size().unstack(fill_value=0))

    반합계 = 성적.groupby("반")["점수"].sum()
    print("\n반별 점수 합계", 반합계.to_dict())
    print("반별 합계의 합", 반합계.sum(), "/ 전체 합계", 성적["점수"].sum())
    print("반별 개수의 합", 성적.groupby("반").size().sum(), "/ 전체 행 수", len(성적))
    수학1반 = 수학.loc[수학["반"] == "1반", "점수"]
    print("1반 수학 점수", 수학1반.tolist(), "/ 합계", 수학1반.sum(), "/ 평균", 수학1반.mean())

    print("\nmini.csv 검산")
    미니 = 정제(pd.read_csv(폴더 / "mini.csv", dtype={"학번": str}))
    반별평균(미니)


if __name__ == "__main__":
    main()
