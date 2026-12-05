from playwright.sync_api import sync_playwright
with sync_playwright() as p:
     browser=p.chromium.launch(headless=False)
     page=browser.new_page()
     page.goto("https://demo.automationtesting.in/Register.html")
     page.wait_for_load_state("load")
     page.locator('//input[@ng-model="FirstName"]').type("Radha")
     page.locator('//input[@ng-model="LastName"]').type("Prabakaran")
     page.locator('//textarea[@ng-model="Adress"]').type("Chennai,Tamil Nadu")
     page.locator('//input[@ng-model="EmailAdress"]').type("radhu.prabakaran@gmail.com")
     page.locator('//input[@ng-model="Phone"]').type("9659309955")
     page.set_input_files('//input[@id="imagesrc"]',"C://Users//radha.prabakaran//OneDrive - Accenture//Desktop//Certificate_by Radha.pptx")
     page.locator('//input[@value="FeMale"]').click()
     page.locator('//input[@id="checkbox1"]').click()
     page.locator('//span[@role="combobox"]').click()
     page.locator('//input[@role="textbox"]').fill("India")
     page.locator('//input[@role="textbox"]').press("Enter")
     page.locator('//div[@id="msdd"]').click()
     l1=page.locator('//a[text()="Polish"]')
     l2=page.locator('//a[text()="Italian"]')
     l3=page.locator('//a[text()="Serbian"]')
     l4=page.locator('//a[text()="English"]')
     l5=page.locator('//a[text()="Hindi"]')
     language_list=[l1,l2,l3,l4,l5]
     for i in language_list:
          i.click()
     page.locator('//label[text()="Skills"]').click()     
     page.locator('//select[@id="Skills"]').select_option("Java")
     page.locator('//select[@id="yearbox"]').select_option("1991")
     page.locator('//select[@placeholder="Month"]').select_option("January")
     page.locator('//select[@id="daybox"]').select_option("8")
     page.wait_for_timeout(5000)

     


