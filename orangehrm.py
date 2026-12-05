from playwright.sync_api import sync_playwright
with sync_playwright() as p:
     browser=p.chromium.launch(headless=False)
     page=browser.new_page()
     page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
     page.wait_for_url("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
     page.locator('//input[@placeholder="Username"]').type("Admin") # type  charecter by char
     page.wait_for_selector('//input[@placeholder="Password"]').fill("admin123") # fill one go locator and wait for selector same
     page.locator('//button[@type="submit"]').click(force=True)
     page.wait_for_timeout(2000)
     page.screenshot(path="C://Playwright//images//orangehrm.png")
     page.go_back()
     page.wait_for_timeout(2000)
     page.go_forward()
     page.wait_for_timeout(2000)
     page.reload()
     page.wait_for_timeout(5000)
