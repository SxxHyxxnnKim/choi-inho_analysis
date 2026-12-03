
import requests
import pandas as pd
from io import StringIO
from pathlib import Path

# 1. 프로젝트 경로 설정
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# 2. 선수 정보
PLAYER_ID = 50707
PLAYER_NAME = "최인호"

# 3. KBO 일자별 기록 페이지
URL = (
    "https://www.koreabaseball.com"
    "/Record/Player/HitterDetail/Daily.aspx"
    f"?playerId={PLAYER_ID}"
)

# 4. HTTP 요청
response = requests.get(URL, timeout=30)
response.raise_for_status()

print(f"Status Code: {response.status_code}")
print(f"Response URL: {response.url}")

# 5. 원본 HTML 저장
html_path = RAW_DIR / "choi_inho_daily.html"
html_path.write_text(response.text, encoding="utf-8")

# 6. HTML 테이블 추출
tables = pd.read_html(StringIO(response.text))

print(f"\n선수명: {PLAYER_NAME}")
print(f"수집된 테이블 개수: {len(tables)}")

# 7. 테이블별 CSV 저장
for i, table in enumerate(tables):

    print(f"\n========== Table {i} ==========")
    print(f"Shape: {table.shape}")
    print(f"Columns: {table.columns.tolist()}")
    print(table.head())

    file_path = RAW_DIR / f"choi_inho_daily_{i}.csv"

    table.to_csv(
        file_path,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Saved: {file_path}")

print("\nDaily data collection completed.")
