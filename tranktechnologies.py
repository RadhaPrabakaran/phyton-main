from playwright.sync_api import sync_playwright
with sync_playwright() as p:
     browser=p.chromium.launch(headless=False)
     page=browser.new_page()
     page.goto("https://www.tranktechnologies.com/")
     page.wait_for_load_state("load")
     #Verticals
     ver=page.locator('(//a[text()="Verticals"])[1]')
     #Trading
     tr1=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
     tr2=page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
     tr3=page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
     tr4=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
     tr5=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
     tr6=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
     tr7=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
     tr_list=[tr1,tr2,tr3,tr4,tr5,tr6,tr7]
     for i in tr_list:
               ver.hover()
               i.click()
               page.wait_for_load_state("load")
               page.go_back()
               page.wait_for_load_state("load")
     page.wait_for_timeout(5000)
     #Retail and Ecomerce
     RE=page.locator('(//strong[text()="Retail and Ecommerce"])[1]')
     RE1=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
     RE2=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
     RE_list=[RE1,RE2]
     for j in RE_list:
               ver.hover()
               RE.hover()
               j.click()
               page.wait_for_load_state("load")
               page.go_back()
    #Health Care
     hc=page.locator('(//a[@href="https://www.tranktechnologies.com/healthcare-mobile-app-development-company"])[1]')
     hc1= page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
     hc2= page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
     hc_list=[hc1,hc2]
     for k in hc_list:
               ver.hover()
               hc.hover()
               k.click()
               page.wait_for_load_state("load")
               page.go_back()
     #Fintech
     ft=page.locator('//strong[text()="Fintech"]')
     ft1= page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
     ft2= page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
     ft_list=[ft1,ft2]
     for l in ft_list:
               ver.hover()
               ft.hover()
               l.click()
               page.wait_for_load_state("load")
               page.go_back()
     #Custom App
     ca=page.locator('//strong[text()="Custom App"]')
     ca1 = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
     ca2 = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
     ca3 = page.locator('(//a[text()="Travel"])[1]')
     ca4 = page.locator('(//a[text()="E-Learning"])[1]')
     ca5 = page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
     ca6 = page.locator('(//a[text()="Real Estate"])[1]')
     ca7 = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
     ca8 = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
     ca_list=[ca1,ca2,ca3,ca4,ca5,ca6,ca7,ca8]
     for m in ca_list:
                    ver.hover()
                    ca.hover()
                    m.click()
                    page.wait_for_load_state("load")
                    page.go_back() 
#technoligies
     tec=page.locator('(//a[text()="Technologies"])[1]')
#Ecommerce developement
     ed1=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
     ed2=page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
     ed3=page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
     ed4=page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
     ed5=page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
     ed6=page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
     ed7=page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
     ed8=page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
     ed9=page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
     ed10=page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
     ed11=page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
     ed12=page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
     ed13=page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
     ed14=page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
     ed15=page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
     ed16=page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
     ed17=page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')
     ed_list=[ed1,ed2,ed3,ed4,ed5,ed6,ed7,ed8,ed9,ed10,ed11,ed12,ed13,ed14,ed15,ed16,ed17]
     for n in ed_list:
                    tec.hover()
                    n.click()
                    page.wait_for_load_state("load")
                    page.go_back()
                    page.wait_for_load_state("load")
     page.wait_for_timeout(5000)
     # Mobile app Deveplement
     mad=page.locator('//strong[text()="Mobile App Development"]')
     mad1=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
     mad2=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
     mad3=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
     mad4=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
     mad5=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
     mad6=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
     mad7=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
     mad8=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
     mad_list=[mad1,mad2,mad3,mad4,mad5,mad6,mad7,mad8]
     for o in mad_list:
                         tec.hover()
                         mad.hover()
                         o.click()
                         page.wait_for_load_state("load")
                         page.go_back()
                         page.wait_for_load_state("load")
     ai= page.locator('//strong[text()="Artificial Intelligence"]')
     tec.hover()
     ai.hover()
     #blog
     blog=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]')
     ct1=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')
     ct2=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"])[1]')
     ct3=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"])[1]')
     ct4=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"])[1]')
     ct5=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"])[1]')
     ct6=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[5]')
     ct7=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"])[1]')
     ct8=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[3]')
     ct9=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"])[1]')
     ct10=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"])[1]')
     ct11=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[5]')
     ct12=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[5]')
     blog.click()
     blog_list=[ct1,ct2,ct3,ct4,ct5,ct6,ct7,ct8,ct9,ct10,ct11,ct12]
     for p in blog_list:
                              p.click()
                              page.wait_for_load_state("load")
                              page.go_back()
                              page.wait_for_load_state("load")
# Contact us
     cnt=page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
     cnt.click()
# Fill the form
     page.locator('(//input[@placeholder="Your Name"])[2]').fill("Radha")     
     page.locator('(//input[@placeholder="Your Mail"])[2]').fill("radhu.prabakaran")
     page.locator('(//input[@placeholder="Enter OTP"])[2]').fill("123456")
     page.locator('(//input[@placeholder="Your Company"])[2]').fill("ACEN")
     page.locator('(//select[@name="service"])[2]').click()
     page.locator('(//select[@name="service"])[2]').select_option("App Development")
     page.locator('(//input[@placeholder="Your Phone"])[2]').fill("9659309955")
     page.locator('(//textarea[@placeholder="Message"])[2]').fill("Intrested in app development contcat in submited mobile number")
# Webdevelopement
     wb=page.locator('//a[@href="https://www.tranktechnologies.com/web-development-company"]')
     wb1=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
     wb2=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
     wb3=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
#UI UX Design
     uud=page.locator('//a[@href="https://www.tranktechnologies.com/ui-ux-design-company"]')
     udd1=page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
     udd2=page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
     udd3=page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
#App Developement
     apd=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
     apd1=page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
     apd2=page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
     apd3=page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
     apd4=page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
     apd5=page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')
#Graphic Design
     gd=page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
     gd1=page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
     gd2=page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
     gd3=page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
     gd4=page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')
     de_list=[wb,wb1,wb2,wb3,uud,udd1,udd2,udd3,apd,apd1,apd2,apd3,apd4,apd5,gd,gd1,gd2,gd3,gd4]
     for a in de_list:
             a.click()
             page.wait_for_load_state("load")
             page.go_back()
             page.wait_for_load_state("load")
# New Window
     ecd=page.locator('(//i[@aria-hidden="true"])[3]')
     ecd.click()
     ecd1=page.locator('//a[@href="https://www.tranktechnologies.com/website-development-company"]')
     aad=page.locator('(//i[@aria-hidden="true"])[4]')
     aad.click()
     aad1=page.locator('//a[@href="https://www.tranktechnologies.com/android-app-development-company"]')
     aad2=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[2]')
#Follow Us
     fb=page.locator('//a[@href="https://www.facebook.com/TrankTechnologies"]')
     ln=page.locator('//a[@href="https://in.linkedin.com/company/trank-technologies-official"]')
     ig=page.locator('//a[@href="https://www.instagram.com/tranktechnologies/"]')
     pt=page.locator('//a[@href="https://in.pinterest.com/tranktechnologies12/"]')
     tw=page.locator('//a[@href="https://twitter.com/tranktechno"]')
     yt=page.locator('//a[@href="https://www.youtube.com/channel/UCWu1Y-tfrXf-Utpaft830Cg"]')
     qu=page.locator('//a[@href="https://www.quora.com/profile/Trank-Technologies-1"]')
     
     page.wait_for_timeout(5000)


