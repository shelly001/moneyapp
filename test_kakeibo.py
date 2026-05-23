"""
가계부 (index_pdf.html) - Playwright 자동화 테스트
모든 시나리오를 순서대로 실행하고 스크린샷을 저장한다.
"""

import os
import sys
from playwright.sync_api import sync_playwright, expect

HTML_PATH = r"C:\Users\User\Desktop\가계부\index_pdf.html"
SS_DIR    = r"C:\Users\User\Desktop\가계부\screenshots"
FILE_URL  = "file:///" + HTML_PATH.replace("\\", "/")

results = {}  # scenario_name -> (passed: bool, note: str)

def ss(page, name):
    path = os.path.join(SS_DIR, name)
    page.screenshot(path=path, full_page=True)
    print(f"  [screenshot] {path}")


def run_tests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 640, "height": 900})
        page = context.new_page()

        # 시나리오 1: 초기 로딩 확인
        print("\n[시나리오 1] 초기 로딩 확인")
        try:
            page.goto(FILE_URL)
            page.wait_for_load_state("networkidle")

            h1 = page.locator("h1").first
            assert "내 가계부" in h1.text_content(), f"제목 오류: {h1.text_content()}"

            month_text = page.locator("#current-month").text_content()
            assert "2026년" in month_text and "5월" in month_text, f"월 표시 오류: {month_text}"

            empty = page.locator(".empty-message").first
            assert "이번 달 내역이 없습니다" in empty.text_content(), "빈 메시지 없음"

            assert page.locator("#total-income").text_content().strip()  == "₩0", "수입 ₩0 아님"
            assert page.locator("#total-expense").text_content().strip() == "₩0", "지출 ₩0 아님"
            assert page.locator("#balance").text_content().strip()       == "₩0", "잔액 ₩0 아님"

            ss(page, "01_initial.png")
            results["시나리오 1: 초기 로딩"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "01_initial.png")
            results["시나리오 1: 초기 로딩"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 2: 지출 추가
        print("\n[시나리오 2] 지출 추가")
        try:
            page.select_option("#input-type", "expense")
            page.wait_for_timeout(200)
            page.fill("#input-amount", "50000")
            page.select_option("#input-category", "식비")
            page.fill("#input-memo", "점심 식사")
            page.click("button[type='submit']")
            page.wait_for_timeout(300)

            items = page.locator(".transaction-item")
            assert items.count() >= 1, "항목이 추가되지 않음"

            amount_el = page.locator(".t-amount.expense").first
            assert amount_el.is_visible(), "expense 클래스 없음"

            expense_text = page.locator("#total-expense").text_content()
            assert "50,000" in expense_text, f"지출 금액 오류: {expense_text}"

            ss(page, "02_add_expense.png")
            results["시나리오 2: 지출 추가"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "02_add_expense.png")
            results["시나리오 2: 지출 추가"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 3: 수입 추가
        print("\n[시나리오 3] 수입 추가")
        try:
            page.select_option("#input-type", "income")
            page.wait_for_timeout(200)

            options = page.locator("#input-category option").all_text_contents()
            expected_income_cats = {"급여", "부수입", "용돈", "기타수입"}
            assert expected_income_cats.issubset(set(options)), f"수입 카테고리 오류: {options}"

            page.fill("#input-amount", "3000000")
            page.select_option("#input-category", "급여")
            page.fill("#input-memo", "월급")
            page.click("button[type='submit']")
            page.wait_for_timeout(300)

            income_els = page.locator(".t-amount.income")
            assert income_els.count() >= 1, "income 클래스 없음"

            balance_text = page.locator("#balance").text_content()
            assert "2,950,000" in balance_text, f"잔액 오류: {balance_text}"

            ss(page, "03_add_income.png")
            results["시나리오 3: 수입 추가"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "03_add_income.png")
            results["시나리오 3: 수입 추가"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 4: 추가 지출 3건
        print("\n[시나리오 4] 추가 지출 3건")
        try:
            extra = [
                ("교통",    "15000",  "지하철"),
                ("쇼핑",    "120000", "옷"),
                ("문화/여가", "30000", "영화"),
            ]
            for cat, amt, memo in extra:
                page.select_option("#input-type", "expense")
                page.wait_for_timeout(100)
                page.fill("#input-amount", amt)
                page.select_option("#input-category", cat)
                page.fill("#input-memo", memo)
                page.click("button[type='submit']")
                page.wait_for_timeout(200)

            items = page.locator(".transaction-item")
            assert items.count() == 5, f"항목 수 오류: {items.count()}"

            ss(page, "04_multiple_expenses.png")
            results["시나리오 4: 추가 지출"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "04_multiple_expenses.png")
            results["시나리오 4: 추가 지출"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 5: 분석 탭 확인
        print("\n[시나리오 5] 분석 탭")
        try:
            page.click(".tab-btn[data-tab='analysis']")
            page.wait_for_timeout(300)

            chart_rows = page.locator(".chart-row")
            assert chart_rows.count() >= 4, f"차트 행 부족: {chart_rows.count()}"

            top3 = page.locator(".top3-item")
            assert top3.count() >= 3, f"TOP3 오류: {top3.count()}"

            assert page.locator("#saving-alerts").is_visible(), "절약 알림 없음"

            summary_text = page.locator("#monthly-summary").text_content()
            assert len(summary_text) > 5, f"요약 문장 오류: {summary_text}"

            ss(page, "05_analysis.png")
            results["시나리오 5: 분석 탭"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "05_analysis.png")
            results["시나리오 5: 분석 탭"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 6: 삭제 기능
        print("\n[시나리오 6] 삭제 기능")
        try:
            page.click(".tab-btn[data-tab='history']")
            page.wait_for_timeout(200)

            before_count = page.locator(".transaction-item").count()
            first_delete_btn = page.locator(".btn-delete").first
            first_delete_btn.click()
            page.wait_for_timeout(300)

            after_count = page.locator(".transaction-item").count()
            assert after_count == before_count - 1, f"삭제 실패: {before_count} -> {after_count}"

            expense_text = page.locator("#total-expense").text_content()
            assert "₩" in expense_text, "지출 카드 오류"

            ss(page, "06_delete.png")
            results["시나리오 6: 삭제"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "06_delete.png")
            results["시나리오 6: 삭제"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 7: 월 이동
        print("\n[시나리오 7] 월 이동")
        try:
            page.click("#btn-prev")
            page.wait_for_timeout(200)

            month_text = page.locator("#current-month").text_content()
            assert "4월" in month_text, f"이전 달 오류: {month_text}"

            empty = page.locator(".empty-message").first
            assert "이번 달 내역이 없습니다" in empty.text_content(), "이전 달 빈 메시지 없음"

            page.click("#btn-next")
            page.wait_for_timeout(200)

            month_text2 = page.locator("#current-month").text_content()
            assert "5월" in month_text2, f"현재 달 복귀 오류: {month_text2}"

            items = page.locator(".transaction-item")
            assert items.count() >= 1, "복귀 후 데이터 없음"

            ss(page, "07_month_nav.png")
            results["시나리오 7: 월 이동"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "07_month_nav.png")
            results["시나리오 7: 월 이동"] = (False, str(e))
            print(f"  FAIL: {e}")

        # 시나리오 8: 유효성 검사
        print("\n[시나리오 8] 유효성 검사")
        try:
            page.fill("#input-amount", "")

            dialog_triggered = {"ok": False, "message": ""}

            def handle_dialog(dialog):
                dialog_triggered["ok"] = True
                dialog_triggered["message"] = dialog.message
                dialog.accept()

            page.on("dialog", handle_dialog)
            page.click("button[type='submit']")
            page.wait_for_timeout(500)

            html5_valid = page.evaluate(
                "document.getElementById('input-amount').validity.valid"
            )
            assert dialog_triggered["ok"] or not html5_valid, "유효성 검사 미작동"

            ss(page, "08_validation.png")
            results["시나리오 8: 유효성 검사"] = (True, "PASS")
            print("  PASS")
        except Exception as e:
            ss(page, "08_validation.png")
            results["시나리오 8: 유효성 검사"] = (False, str(e))
            print(f"  FAIL: {e}")

        browser.close()

    print("\n" + "=" * 55)
    print("테스트 결과 요약")
    print("=" * 55)
    all_pass = True
    for name, (passed, note) in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status}  {name}: {note}")
        if not passed:
            all_pass = False
    print("=" * 55)
    print("전체 결과:", "PASS" if all_pass else "FAIL")
    return results


if __name__ == "__main__":
    run_tests()
