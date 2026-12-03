
import requests
import pandas as pd
from io import StringIO
from pathlib import Path

# 프로젝트 경로 설정
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# 선수 정보
PLAYER_ID = 50707
PLAYER_NAME = "최인호"

# KBO 공식 기록 페이지
URL = (
    "https://www.koreabaseball.com"
    "/Record/Player/HitterDetail/Basic.aspx"
    f"?playerId={PLAYER_ID}"
)

# HTTP 요청
response = requests.get(URL, timeout=30)
response.raise_for_status()

# 원본 HTML 저장
html_path = RAW_DIR / "choi_inho_basic.html"
html_path.write_text(response.text, encoding="utf-8")

# HTML 테이블 추출
tables = pd.read_html(StringIO(response.text))

print(f"선수명: {PLAYER_NAME}")
print(f"수집된 테이블 개수: {len(tables)}")

# 테이블 확인 및 CSV 저장
for i, table in enumerate(tables):
    print(f"\n========== Table {i} ==========")
    print(f"Shape: {table.shape}")
    print(table.head())

    file_path = RAW_DIR / f"choi_inho_table_{i}.csv"

    table.to_csv(
        file_path,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Saved: {file_path}")

print("\nData collection completed.")
