# tradingagents-skills

TauricResearch/TradingAgents(Apache-2.0, 커밋 1d94c9c)의 `specs/skills`를 클로드에서 쓰도록 고친 스킬 모음.
원본은 그 앱 전용 도구를 부르도록 쓰여 있어서, 도구 이름을 Twelve Data 커넥터·웹 검색·파이썬 계산으로 바꿨다.
바꾼 대응표는 `TOOLS.md`, 가격 지표 계산은 `_tools/price_metrics.py`(표준 라이브러리만 사용).

## 들어 있는 스킬 (주간 시장 점검용 8개)

| 스킬 | 쓰임 |
|---|---|
| technical-analysis | 추세·모멘텀·지지·저항 (주간 보고 A) |
| performance-comparison | 여러 종목·자산 비교표 (B) |
| macro-outlook | 경기·금리·신용·변동성 (D·E) |
| sector-review | 업종 성과와 순환 (G) |
| risk-assessment | 보유 종목 위험 (보유 종목 의견) |
| company-snapshot | 종목 한눈에 보기 (진입 후보) |
| earnings-preview | 실적 발표 전 점검 (진입 후보·다음 주 일정) |
| relative-valuation | 동종업체 대비 가치 (진입 후보) |

나머지 8개(dcf-valuation, earnings-review, filing-review, full-analysis, market-brief, portfolio-review, scenario-analysis, thesis-review)는 아직 원본 상태라 이 폴더에 넣지 않았다.

이 폴더는 저장소의 `skills/` 밖에 있어서 문서 자동 검사(docs-completeness)와 skills-index 대상이 아니다.
각 SKILL.md 첫머리에 원본에서 고쳤다는 표시가 있다(Apache-2.0 4(b)).
