# tradingagents-skills

TauricResearch/TradingAgents(Apache-2.0, 커밋 1d94c9c)의 `specs/skills`를 클로드에서 쓰도록 고친 스킬 모음.
원본은 그 앱 전용 도구를 부르도록 쓰여 있어서, 도구 이름을 Twelve Data 커넥터·웹 검색·파이썬 계산으로 바꿨다.
바꾼 대응표는 `TOOLS.md`, 가격 지표 계산은 `_tools/price_metrics.py`(표준 라이브러리만 사용).

## 들어 있는 스킬 (16개)

| 스킬 | 쓰임 | 주간 보고 |
|---|---|---|
| technical-analysis | 추세·모멘텀·지지·저항 | A |
| performance-comparison | 여러 종목·자산 비교표 | B |
| macro-outlook | 경기·금리·신용·변동성 | D·E |
| sector-review | 업종 성과와 순환 | G |
| risk-assessment | 한 종목의 위험 | 보유 종목 의견 |
| company-snapshot | 종목 한눈에 보기 | 진입 후보 |
| earnings-preview | 실적 발표 전 점검 | 진입 후보·다음 주 일정 |
| relative-valuation | 동종업체 대비 가치 | 진입 후보 |
| market-brief | 오늘 시장에서 움직인 것과 이유 | — |
| earnings-review | 지난 분기 실적 검토 | — |
| filing-review | 10-K·10-Q(국내는 사업보고서) 위험 요인 변화 | — |
| dcf-valuation | 현금흐름 할인 가치평가 | — |
| scenario-analysis | 낙관·기본·비관 시나리오 | — |
| portfolio-review | 보유 종목 묶음의 위험 | — |
| full-analysis | 한 종목 종합 분석 | — |
| thesis-review | 투자 판단 반대 검증 | — |

## 계산기 (`_tools/`, 표준 라이브러리만)

| 파일 | 대신하는 원본 도구 |
|---|---|
| price_metrics.py | returns_risk, beta |
| dcf.py | dcf |
| portfolio_risk.py | portfolio_risk, optimize_portfolio |

이 폴더는 저장소의 `skills/` 밖에 있어서 문서 자동 검사(docs-completeness)와 skills-index 대상이 아니다.
각 SKILL.md 첫머리에 원본에서 고쳤다는 표시가 있다(Apache-2.0 4(b)).
