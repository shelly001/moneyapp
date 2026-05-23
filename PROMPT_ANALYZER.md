# 분석 엔진 구현 명세: 소비 분석 함수

**역할:** spending-analyzer
**참조 문서:** PRD.md, PROMPT_BACKEND.md
**구현 언어:** 순수 JavaScript (브라우저 환경)
**파일명:** `analyzer.js` (최종적으로 `index_pdf.html` 내 `<script>` 태그로 통합)

---

## 구현할 함수 목록

- `calcSummary(transactions)`: 총수입·총지출·잔액 계산
- `calcCategoryBreakdown(transactions)`: 카테고리별 지출 금액·비율 (금액 내림차순)
- `getTop3Categories(breakdown)`: 상위 3개 카테고리
- `getSavingAlerts(breakdown, totalIncome)`: 수입 30% 초과 카테고리
- `generateMonthlySummary(summary, breakdown)`: 한국어 요약 문장 생성
