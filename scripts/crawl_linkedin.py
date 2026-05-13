import time
import re
from playwright.sync_api import sync_playwright

# Nhập trực tiếp email và password
LINKEDIN_EMAIL = "lehungphuc1407@gmail.com"
LINKEDIN_PASSWORD = "lehungphuc123@"

with sync_playwright() as p:
    print("\n🌐 Đang mở Chrome...")
    browser = p.chromium.launch(headless=False, slow_mo=300)
    page = browser.new_page()
    
    # Đăng nhập
    print("🔐 Đang đăng nhập LinkedIn...")
    page.goto("https://www.linkedin.com/login")
    time.sleep(2)
    
    page.fill('#username', LINKEDIN_EMAIL)
    page.fill('#password', LINKEDIN_PASSWORD)
    page.click("button[type='submit']")
    
    print("⏳ Chờ đăng nhập...")
    time.sleep(8)
    
    # Đi đến trang tìm kiếm Data Analyst
    search_url = "https://www.linkedin.com/jobs/search-results/?keywords=data%20analyst&origin=BLENDED_SEARCH_RESULT_NAVIGATION_JOB_CARD"
    print(f"\n🔍 Đang truy cập: {search_url}")
    page.goto(search_url)
    time.sleep(5)
    
    # Chờ danh sách job tải
    page.wait_for_selector(".jobs-search-results__list", timeout=15000)
    
    # Lấy danh sách job cards
    job_cards = page.query_selector_all(".job-card-container")
    print(job_cards)