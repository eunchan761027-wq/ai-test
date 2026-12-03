from pathlib import Path

import pandas as pd

from analysis import 반별평균, 정제


폴더 = Path(__file__).resolve().parent
성적 = 정제(pd.read_csv(폴더 / "scores_2026.csv", dtype={"학번": str}))
미니 = 정제(pd.read_csv(폴더 / "mini.csv", dtype={"학번": str}))


def test_정제_후_행_수():
    assert len(성적) == 100


def test_반_이름이_두_종류():
    assert sorted(성적["반"].unique()) == ["1반", "2반"]


def test_반별_합계와_전체_합계():
    반별합계 = 성적.groupby("반")["점수"].sum()
    assert 반별합계.sum() == 성적["점수"].sum()


def test_미니_1반_평균():
    assert 반별평균(미니)["1반"] == 80.0
