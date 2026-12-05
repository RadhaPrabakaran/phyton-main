from playwright.sync_api import sync_playwright
with sync_playwright() as p:
     browser=p.chromium.launch(headless=False)
     page=browser.new_page()
     page.goto("https://uncodemy.com/")
     page.wait_for_load_state("load")
     cat=page.locator('//span[@id="categoriesBtn"]')
     fsd=page.locator('//a[text()="Full-Stack-Development"]')
     ds=page.locator('//a[text()="Data Science"]')
     st=page.locator('(//a[text()="Software Testing"])[1]')
     ct=page.locator('//a[text()="Cloud Tools"]')
     dm=page.locator('(//a[text()="Digital Marketing"])[1]')
     jt=page.locator('//a[text()="Java Technology+"]')
     ns=page.locator('//a[text()="Network & Security"]')
     pl=page.locator('//a[text()="Programming Language"]')
     cadt=page.locator('//a[text()="CAD Training"]')
     gd=page.locator('(//a[text()="Graphic Designing"])[1]')
     # full stack options 
     fsd1=page.locator('(//a[@href="/course/full-stack-with-nodejs-training-course-in-noida"])[1]')
     fsd2=page.locator('(//a[@href="/course/python-full-stack-training-course-in-noida"])[1]')
     fsd3=page.locator('(//a[@href="/course/java-full-stack-using-react-training-course-in-noida"])[1]')
     fsd4=page.locator('(//a[@href="/course/web-designing-training-course-in-noida"])[1]')
     fsd5=page.locator('(//a[@href="/course/web-development-training-course-in-noida"])[1]')
     fsd6=page.locator('(//a[@href="/course/frontend-development-training-course-in-noida"])[1]')
     fsd7=page.locator('(//a[@href="/course/angular-training-course-in-noida"])[1]')
     fsd8=page.locator('(//a[@href="/course/react-js-training-course-in-noida"])[1]')
     fsd9=page.locator('(//a[@href="/course/data-structure-and-algorithm-training-course-in-noida"])[1]')
     fsd10=page.locator('(//a[@href="/course/mean-stack-development-training-course-in-noida"])[1]')
     fsd11=page.locator('(//a[@href="/course/mern-stack-development-training-course-in-noida"])[1]')
     fsd_list=[fsd1,fsd2,fsd3,fsd4,fsd5,fsd6,fsd7,fsd8,fsd9,fsd10,fsd11]
     for i in fsd_list:
          cat.hover()
          fsd.hover()
          i.click()
          page.wait_for_load_state("load")
          page.go_back()
          page.wait_for_load_state("load")
     # Data Science
     ds1=page.locator('(//a[@href="/course/python-training-course-in-noida"])[1]')
     ds2=page.locator('(//a[@href="/course/data-analytics-using-python-training-course-in-noida"])[1]') 
     ds3=page.locator('(//a[@href="/course/data-science-machine-learning-using-python-training-course-in-noida"])[1]') 
     ds4=page.locator('(//a[@href="/course/machine-learning-using-python-training-course-in-noida"])[1]') 
     ds5=page.locator('(//a[@href="/course/ai-using-python-training-course-in-noida"])[1]')
     ds_list=[ds1,ds2,ds3,ds4,ds5]
     for j in ds_list:
          cat.hover()
          ds.hover()
          j.click()
          page.wait_for_load_state("load")
          page.go_back()
     #Software Testing
     st1=page.locator('(//a[@href="/course/software-testing-training-course-in-noida"])[1]')
     st2=page.locator('(//a[@href="/course/automation-testing-course-in-noida"])[1]')
     st3=page.locator('(//a[@href="/course/playwright-training-course-in-noida"])[1]')
     st4=page.locator('(//a[@href="/course/manual-testing-course-in-noida"])[1]')
     st5=page.locator('(//a[@href="/course/istqb-training-course-in-noida"])[1]')
     st6=page.locator('(//a[@href="/course/manual-testing-course-in-noida"])[2]')
     st_list=[st1,st2,st3,st4,st5,st6]
     for k in st_list:
               cat.hover()
               st.hover()
               k.click()
               page.wait_for_load_state("load")
               page.go_back()
     # Cloud Testing          
     ct1=page.locator('(//a[@href="/course/microsoft-azure-training-course-in-noida"])[1]')
     ct2=page.locator('(//a[@href="/course/devops-training-course-in-noida"])[1]')
     ct3=page.locator('(//a[@href="/course/aws-training-course-in-noida"])[1]')
     ct4=page.locator('(//a[@href="/course/cloud-computing-training-course-in-noida"])[1]')
     ct5=page.locator('(//a[@href="/course/salesforce-training-course-in-noida"])[1]') 
     ct_list=[ct1,ct2,ct3,ct4,ct5]
     for l in ct_list:
                    cat.hover()
                    ct.hover()
                    l.click()
                    page.wait_for_load_state("load")
                    page.go_back()         
     #Digital Marketing
     dm1=page.locator('(//a[@href="/course/digital-marketing-training-course-in-noida"])[1]')
     dm2=page.locator('(//a[@href="/course/advance-digital-marketing-training-course-in-noida"])[1]')
     dm3=page.locator('(//a[@href="/course/seo-training-course-in-noida"])[1]')
     dm_list=[dm1,dm2,dm3]
     for m in dm_list:
                    cat.hover()
                    dm.hover()
                    m.click()
                    page.wait_for_load_state("load")
                    page.go_back()
     # Java Technoligies               
     jt1=page.locator('(//a[@href="/course/java-training-course-in-noida"])[1]')
     jt2=page.locator('(//a[@href="/course/java-for-beginners-training-course-in-noida"])[1]')
     jt3=page.locator('(//a[@href="/course/java-expert-training-course-in-noida"])[1]')               
     jt4=page.locator('(//a[@href="/course/spring-boot-microservices-security-with-hibernate-training-course-in-noida"])[1]')
     jt_list=[jt1,jt2,jt3,jt4]
     for n in jt_list:
                         cat.hover()
                         jt.hover()
                         n.click()
                         page.wait_for_load_state("load")
                         page.go_back()
     #Network & Security                  
     ns1=page.locator('(//a[@href="/course/ethical-hacking-course-in-noida"])[1]')
     ns2=page.locator('(//a[@href="/course/cyber-security-training-course-in-noida"])[1]')
     ns3=page.locator('(//a[@href="/course/ccnp-training-course-in-noida"])[1]')
     ns4=page.locator('(//a[@href="/course/mcsa-training-course-in-noida"])[1]')
     ns5=page.locator('(//a[@href="/course/vmware-training-course-in-noida"])[1]')
     ns_list=[ns1,ns2,ns3,ns4,ns5]
     for o in ns_list:
                         cat.hover()
                         ns.hover()
                         o.click()
                         page.wait_for_load_state("load")
                         page.go_back()
     # Programming Language  
     pl1=page.locator('(//a[@href="/course/c-with-data-structure-and-algorithm-training-course-in-noida"])[1]')
     pl2=page.locator('(//a[@href="/course/cpptraining-training-course-in-noida"])[1]') 
     pl3=page.locator('(//a[@href="/course/net-4-months-training-course-in-noida"])[1]') 
     pl4=page.locator('(//a[@href="/course/dotnet-full-stack-training-course-in-noida"])[1]')                                      
     pl5=page.locator('(//a[@href="/course/r-programming-training-course-in-noida"])[1]') 
     pl_list=[pl1,pl2,pl3,pl4,pl5]
     for q in pl_list:
                         cat.hover()
                         pl.hover()
                         q.click()
                         page.wait_for_load_state("load")
                         page.go_back()
     #CAD Training 
     cadt1=page.locator('(//a[@href="/course/autocad-training-course-in-noida"])[1]')
     cadt2=page.locator('(//a[@href="/course/cnc-programming-training-course-in-noida"])[1]')
     cadt_list=[cadt1,cadt2]
     for x in cadt_list:
                         cat.hover()
                         cadt.hover()
                         x.click()
                         page.wait_for_load_state("load")
                         page.go_back() 
     #Graphic Designing 
     gd1=page.locator('(//a[@href="/course/graphic-designing-training-course-in-noida"])[1]')
     gd2=page.locator('(//a[@href="/course/uiux-training-course-in-noida"])[1]')
     gd_list=[gd1,gd2]
     for s in gd_list:
                         cat.hover()
                         gd.hover()
                         s.click()
                         page.wait_for_load_state("load")
                         page.go_back()
     print("Success")                                                                       
     page.wait_for_timeout(5000) 
