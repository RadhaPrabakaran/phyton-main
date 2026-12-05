from playwright.sync_api import sync_playwright
with sync_playwright() as p:
     browser=p.chromium.launch(headless=False)
     page=browser.new_page()
     page.goto("https://demo.automationtesting.in/Alerts.html")
     page.wait_for_load_state("load")
     #alert_with_Ok = page.locator('//a[@href="#OKTab"]')
     alert_box = page.locator('//button[@onclick="alertbox()"]')
     page.once("dialog", lambda dialog: dialog.accept())
     alert_box.click()
     page.wait_for_timeout(2000)     
     alert_with_Ok_Cncel = page.locator('//a[@href="#CancelTab"]')
     alert_with_Ok_Cncel.click()

     confirmation_box = page.locator('//button[@onclick="confirmbox()"]')
     page.once("dialog", lambda dialog: dialog.dismiss())
     confirmation_box.click()
     page.wait_for_timeout(5000)

     alert_with_textbox = page.locator('//a[@href="#Textbox"]')
     alert_with_textbox.click()
     prompt_box = page.locator('//button[@onclick="promptbox()"]')
     page.once('dialog', lambda dialog: dialog.accept("Radha"))
     prompt_box.click()
     page.wait_for_timeout(5000)


     