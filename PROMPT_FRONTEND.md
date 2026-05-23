# 프론트엔드 구현 명세: index_pdf.html

**역할:** frontend-developer
**참조 문서:** PRD.md, PROMPT_BACKEND.md, PROMPT_ANALYZER.md
**산출물:** `index_pdf.html` (단일 파일, 서버 불필요)

---

## 개요

`data_layer.js`(localStorage CRUD)와 `analyzer.js`(분석 함수)를 단일 HTML 파일에 통합하여  
완전히 동작하는 가계부 웹 애플리케이션을 구현한다.  
외부 CDN 의존 없이 순수 HTML/CSS/JavaScript만 사용한다.

## 주요 구성

- Header: 앱 제목 + 월 선택기 (← 2026년 5월 →)
- 요약 카드 3개: 이번 달 수입 / 이번 달 지출 / 잔액
- 탭: 내역 탭 (추가 폼 + 목록) / 분석 탭 (바 차트 + Top3 + 절약 알림 + 요약 문장)
- 색상: 수입 #2563eb, 지출 #dc2626, 잔액 양수 #16a34a
- 반응형: 최소 360px 지원
