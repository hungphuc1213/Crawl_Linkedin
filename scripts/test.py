from playwright.sync_api import sync_playwright
import time
import re
import code

# Khởi tạo browser và đăng nhập
p = sync_playwright().start()
browser = p.chromium.launch(headless=False, slow_mo=500)
page = browser.new_page()

# Đăng nhập
print("🔐 Đang đăng nhập...")
page.goto("https://www.linkedin.com/login")
time.sleep(2)
page.fill('#username', "lehungphuc1407@gmail.com")
page.fill('#password', "lehungphuc123@")
page.click("button[type='submit']")
time.sleep(8)

# Vào trang tìm kiếm
print("🔍 Đang vào trang tìm kiếm...")
page.goto("https://www.linkedin.com/jobs/search-results/?keywords=data%20analyst")
time.sleep(5)

# Đợi danh sách job tải
print("⏳ Đợi danh sách job tải...")
try:
    # Thử nhiều selector khác nhau
    page.wait_for_selector(".jobs-search-results__list", timeout=10000)
    print("✅ Đã tìm thấy danh sách job")
except:
    print("⚠️ Không tìm thấy .jobs-search-results__list")
    page.screenshot(path="debug_no_list.png")
    print("📸 Đã chụp ảnh debug -> debug_no_list.png")

# Tìm job đầu tiên với nhiều selector
print("🔍 Đang tìm job đầu tiên...")
selectors = [
    ".job-card-container",
    ".jobs-search-results__list-item",
    ".job-card-list__title",
    "li[data-occludable-job-id]"
]

first_job = None
for selector in selectors:
    first_job = page.query_selector(selector)
    if first_job:
        print(f"✅ Tìm thấy job với selector: {selector}")
        break

if first_job:
    print("📌 Click vào job đầu tiên...")
    first_job.click()
    time.sleep(3)
    print("✅ Đã click thành công!")
else:
    print("❌ Không tìm thấy job nào!")
    print("📸 Chụp ảnh để debug...")
    page.screenshot(path="debug_no_job_found.png")
    print("🔍 Kiểm tra ảnh debug_no_job_found.png để xem cấu trúc trang")
    
    # In ra HTML của khu vực kết quả
    html = page.inner_html("body")
    with open("debug_page.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("💾 Đã lưu HTML -> debug_page.html")

print("\n✅ Đã sẵn sàng! Bây giờ bạn có thể chạy từng dòng lệnh bên dưới:")
print("-" * 50)

# Mở interactive shell
code.interact(local=locals())