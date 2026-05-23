# 백엔드 구현 명세: localStorage CRUD 레이어

**역할:** backend-developer
**참조 문서:** PRD.md
**구현 언어:** 순수 JavaScript (브라우저 환경)
**파일명:** `data_layer.js` (최종적으로 `index_pdf.html` 내 `<script>` 태그로 통합)

---

## 개요

서버 없이 브라우저 `localStorage`를 데이터 저장소로 사용하는 CRUD 레이어를 구현한다.  
모든 거래 데이터는 `localStorage` 키 `"kakeibo_transactions"` 에 JSON 배열로 저장된다.

---

## 구현할 함수 목록

- `generateId()`: Date.now() + Math.random() 기반 고유 ID 생성
- `getTransactions()`: 전체 내역 반환 (파싱 실패 시 빈 배열)
- `getTransactionsByMonth(year, month)`: 월 필터링 + 날짜 내림차순 정렬
- `addTransaction(transaction)`: id 자동 생성 후 저장, 저장된 객체 반환
- `deleteTransaction(id)`: id로 삭제, 성공 여부 boolean 반환
